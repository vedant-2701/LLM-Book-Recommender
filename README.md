# 📚 LLM-Book-Recommender

An intelligent book recommendation system powered by semantic search and large language models. This project uses LangChain, ChromaDB, and Gradio to provide personalized book recommendations based on natural language queries, with advanced filtering by category and emotional tone.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![LangChain](https://img.shields.io/badge/🦜🔗-LangChain-green.svg)
![Gradio](https://img.shields.io/badge/Gradio-UI-orange.svg)
<!-- ![License](https://img.shields.io/badge/license-MIT-blue.svg) -->

## ✨ Features

- **Semantic Search**: Find books using natural language descriptions instead of exact keywords
- **Multi-Filter System**: Filter recommendations by:
  - Book categories (Fiction, Non-Fiction, Science, etc.)
  - Emotional tones (Happy, Sad, Suspenseful, Surprising, Angry)
- **Vector Database**: Efficient similarity search using ChromaDB with SpaCy embeddings
- **Interactive UI**: User-friendly Gradio dashboard for easy exploration
- **Rich Metadata**: Includes book covers, descriptions, authors, and emotional analysis

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager
- SpaCy English model (`en_core_web_sm`)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/vedant-2701/LLM-Book-Recommender.git
   cd LLM-Book-Recommender
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download SpaCy model**
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Set up environment variables**
   
   Create a `.env` file in the root directory:
   ```env
   HUGGINGFACEHUB_API_TOKEN=your_huggingface_token_here
   ```

### Running the Application

```bash
python gradio-dashboard.py
```

The Gradio interface will launch in your default browser at `http://localhost:7860`

## 📊 Project Structure

```
Book-recommendation/
├── assets/
│   └── images/
│       └── cover-not-found.jpg          # Default book cover image
├── data/
│   ├── books.csv                        # Raw book data
│   ├── books_cleaned.csv                # Cleaned book data
│   ├── books_categorized.csv            # Books with categories
│   ├── books_with_emotions.csv          # Books with emotion scores
│   └── tagged_descriptions.txt          # Tagged descriptions
├── db/
│   └── chroma.sqlite3                   # ChromaDB vector database
├── notebooks/
│   ├── setup.ipynb                      # Initial setup and data loading
│   ├── data-cleaning.ipynb              # Data preprocessing
│   ├── vector_search.ipynb              # Vector DB creation
│   ├── text-classification.ipynb        # Category classification
│   └── sentiment-analysis.ipynb         # Emotion detection
├── venv/                                # Virtual environment
├── .env                                 # Environment variables
├── .gitignore                           # Git ignore rules
├── gradio-dashboard.py                  # Main application
├── requirements.txt                     # Python dependencies
└── README.md                            # This file
```

## 🛠️ Technology Stack

- **LangChain**: Framework for building LLM applications
- **ChromaDB**: Vector database for semantic search
- **SpaCy**: NLP library for embeddings
- **Gradio**: UI framework for ML applications
- **Pandas & NumPy**: Data manipulation
- **Transformers**: Hugging Face models for NLP tasks
- **Python-dotenv**: Environment variable management

## 📝 How It Works

1. **Data Processing Pipeline**
   - Raw book data is cleaned and preprocessed
   - Categories are assigned using text classification
   - Emotional tones are extracted using sentiment analysis
   - Book descriptions are converted to vector embeddings

2. **Vector Search**
   - User queries are embedded using SpaCy
   - Semantic similarity search retrieves relevant books
   - Results are ranked by similarity scores

3. **Smart Filtering**
   - Category filter narrows down by genre
   - Tone filter sorts by emotional content
   - Results are limited to top recommendations

4. **User Interface**
   - Clean, intuitive Gradio interface
   - Gallery view with book covers
   - Truncated descriptions for better readability
   - Real-time recommendations

## 🎯 Usage Examples

### Example Queries

- *"A thrilling mystery novel with unexpected twists"*
- *"Heartwarming story about family and friendship"*
- *"Science fiction adventure in space"*
- *"Self-help book about productivity and success"*

### Filtering Options

- **Categories**: All, Fiction, Non-Fiction, Science, History, Biography, etc.
- **Tones**: All, Happy, Sad, Suspenseful, Surprising, Angry

## 📓 Notebooks

The project includes Jupyter notebooks for each stage of development:

1. **setup.ipynb**: Initial data exploration and environment setup
2. **data-cleaning.ipynb**: Data preprocessing and cleaning
3. **vector_search.ipynb**: Vector database creation and testing
4. **text-classification.ipynb**: Book category classification
5. **sentiment-analysis.ipynb**: Emotional tone analysis

## 🔑 API Keys

This project supports multiple LLM providers:
- **Hugging Face**: For open-source models

Add your API keys to the `.env` file (see Installation step 5).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<!-- ## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details. -->

## 🙏 Acknowledgments

- Dataset sourced from Kaggle
- Built with LangChain and Gradio frameworks
- Embeddings powered by SpaCy
- Vector storage by ChromaDB

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

**Made with ❤️**