import pandas as pd
import numpy as np
from dotenv import load_dotenv

import gradio as gr

from langchain_chroma import Chroma     # For local vector DB (open-source)
from langchain_community.embeddings.spacy_embeddings import SpacyEmbeddings

# Load environment variables from .env file
load_dotenv()

# Load the data
books = pd.read_csv("./data/books_with_emotions.csv")

# Now to show book cover page but the size is not same so make the size equal
books["large_thumbnail"] = books["thumbnail"] + "?fife=w800-"

# Some books have no cover page so we will use default image
books["large_thumbnail"] = np.where(
    books["large_thumbnail"].isna(),
    "./assets/images/cover-not-found.jpg",
    books["large_thumbnail"],
)

# load the existing vector database
embeddings = SpacyEmbeddings(model_name="en_core_web_sm")

# load the existing Chroma database from the persist directory
db_books = Chroma(persist_directory="./db", embedding_function=embeddings)

# Function to retrieve book recommendations based on semantic similarity and optional filters
def retrieve_semantic_recommendations(
        query: str,
        category: str = None,
        tone: str = None,
        initial_top_k: int = 50,
        final_top_k: int = 16,
) -> pd.DataFrame:
    """Retrieve book recommendations based on semantic similarity and optional filters."""

    # Initial similarity search
    recs = db_books.similarity_search(query, k=initial_top_k)
    
    # Get isbn13 from the description i.e. page_content as stored in vector DB
    books_list = [int(rec.page_content.strip('"').split()[0]) for rec in recs]

    # Get the book details from the original dataframe
    books_recs = books[books["isbn13"].isin(books_list)].head(final_top_k)

    # Filter based on category
    if category != "All":
        books_recs = books_recs[books_recs["simplified_category"] == category][:final_top_k]
    else:
        books_recs = books_recs.head(final_top_k)

    # Filter based on tone
    if tone and tone != "All":
        tone_mapping = {
            "Happy": "joy",
            "Surprising": "surprise", 
            "Angry": "anger",
            "Suspenseful": "fear",
            "Sad": "sadness"
        }
        
        emotion_column = tone_mapping.get(tone)
        if emotion_column and emotion_column in books_recs.columns:
            books_recs = books_recs.sort_values(
                by=emotion_column, 
                ascending=False, 
                na_position='last',
                inplace=True
            ).head(final_top_k)

    return books_recs

# Function to display book recommendations in a grid format
def recommend_books(
        query: str,
        category: str = None,
        tone: str = None,
) -> list[tuple[str, str]]:
    """Display book recommendations in a grid format."""

    # Function to truncate description
    def truncate_description(
            description: str, 
            max_words: int = 30
        ) -> str:
        """Truncate the description to a maximum number of words."""

        if pd.isna(description) or not isinstance(description, str):
            return 'No description available.'
        
        description_words = description.strip().split()
        return ' '.join(description_words[:max_words]) + ('...' if len(description_words) > max_words else '')

    # Function to format authors
    def format_authors(
            authors: str
        ) -> str:
        """Format the authors string."""

        authors_split = authors.split(';')

        if len(authors_split) == 0 or pd.isna(authors_split[0]):
            return 'Unknown Author'
        elif len(authors_split) == 1:
            return authors_split[0]
        
        return f"{', '.join(authors_split[:-1])}, and {authors_split[-1]}"
    
    # Retrieve book recommendations
    recommendations = retrieve_semantic_recommendations(query, category, tone)

    results = []

    for _, row in recommendations.iterrows():

        # For Description truncation
        description = truncate_description(row.get('description', ''), max_words=30)

        # For Authors 
        authors = format_authors(row.get('authors', ''))

        # Create caption with title, authors, and truncated description
        caption = f"{row.get('title', 'No Title')} by {authors}: {description}"

        # Append the image URL and caption to results
        results.append(
            (
                row.get('large_thumbnail', './assets/images/cover-not-found.jpg'),
                caption
            )
        )
    # Return the results
    return results


# Define the categories and tones for filtering
categories = ["All"] + sorted(books["simplified_category"].dropna().unique().tolist())
tones = ["All", "Happy", "Sad", "Suspenseful", "Surprising", "Angry"]

# Create the Gradio interface
with gr.Blocks(theme=gr.themes.Glass()) as dashboard:
    gr.Markdown(
        "# Semantic Book Recommender 📚",
    )

    with gr.Row():
        # Input components for user query for searching books
        user_query = gr.Textbox(
            label="Enter your book description or keywords",
            placeholder="e.g., A thrilling mystery novel with unexpected twists",
            lines=2,
        )
        
        # Dropdown for category selection
        category_dropdown = gr.Dropdown(
            label="Select Category",
            choices=categories,
            value="All",
            interactive=True,
            elem_id="category-dropdown"
        )

        # Dropdown for tone selection
        tone_dropdown = gr.Dropdown(
            label="Select Tone",
            choices=tones,
            value="All",
            interactive=True,
            elem_id="tone-dropdown"
        )

        submit_button = gr.Button("Get Recommendations", variant="primary")
    
    # Output components to display book recommendations
    gr.Markdown("### Recommended Books:")

    output = gr.Gallery(
        label="Book Recommendations",
        elem_id="book-gallery",
        columns=8,
        rows=2,
        height="auto",
    )

    # Define the interaction
    submit_button.click(
        fn=recommend_books,
        inputs=[user_query, category_dropdown, tone_dropdown],
        outputs=output,
    )

if __name__ == "__main__":
    dashboard.launch(debug=True, share=True)