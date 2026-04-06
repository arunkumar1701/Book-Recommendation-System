# 📚 Hybrid DL-BN Book Recommendation System

A state-of-the-art hybrid book recommendation system that combines **Deep Learning (DL)** for semantic understanding with **Bayesian Networks (BN)** for probabilistic reasoning and personalization.

## 🚀 Overview

This project implements a multi-stage recommendation pipeline:
1.  **Candidate Generation (DL)**: Uses transformer-based embeddings (`all-MiniLM-L6-v2`) to find books semantically similar to a user's query.
2.  **Personalized Re-ranking (BN)**: A 6-node Bayesian Network adjusts the DL scores based on user preferences, book popularity, sentiment analysis, and reading length.
3.  **Hybrid Integration**: Combines both scores using a weighted formula:
    `Final Score = DL_Score × (α × BN_Probability + (1-α))`

## 🛠️ System Architecture

### 🧠 Bayesian Network Component
The model captures complex dependencies between:
- **Sentiment**: Analysis of book descriptions.
- **UserPreference**: Grouped users (GenreFan, AuthorLoyal, CasualReader, DiverseReader).
- **Genre & Popularity**: Real-world attributes affecting recommendation likelihood.
- **ReadLength**: Categorized page counts.

### 🔍 Deep Learning Component
- **Model**: `sentence-transformers/all-MiniLM-L6-v2`
- **Function**: Transforms raw text descriptions into high-dimensional vectors for semantic search.

## 📁 Project Structure

```bash
├── 🧠 Models & Logic
│   ├── bayesian_network.py      # Core BN recommender class
│   ├── bn_inference.py          # BN probability calculations
│   ├── dl_bn_integration.py     # Hybrid scoring logic
│   └── text-classification.ipynb # Emotion/Sentiment training
│
├── 📊 Data & Assets
│   ├── books_with_emotions.csv  # Main dataset with sentiment scores
│   ├── fitted_bn.pkl           # Pre-trained BN model
│   └── bn_visualization.png     # Network structure graph
│
├── 🖥️ Interfaces
│   ├── run_project.py           # Main Gradio dashboard
│   ├── working_dashboard.py     # Stable UI version
│   └── simple_dashboard.py      # Minimalist interface
│
└── 📋 Documentation
    ├── REVIEW_SUMMARY.md        # Technical review notes
    └── requirements.txt         # Dependency list
```

## ⚙️ Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/arunkumar1701/Book-Recommendation-System.git
    cd Book-Recommendation-System
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🚦 Usage

### Launch the Dashboard
To start the interactive web interface (powered by Gradio):
```bash
python run_project.py
```
*The interface will be available at `http://localhost:7860`.*

### Key Features in UI:
- **Semantic Search**: Describe a book, and the DL model finds matches.
- **Personalized Filters**: Filter by category and emotional tone.
- **Explainability**: View why a book was recommended via BN probability tables.
- **Live Visualization**: See the Bayesian Network structure in real-time.

## 📈 Evaluation
The system is evaluated based on:
- **Precision@K** & **Recall@K**
- **MRR** (Mean Reciprocal Rank)
- **NDCG** (Normalized Discounted Cumulative Gain)

---
*Developed for PR Semester project.*
