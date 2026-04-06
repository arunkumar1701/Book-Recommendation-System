import pandas as pd
import numpy as np
import gradio as gr
from bayesian_network import BookRecommenderBN
import warnings
warnings.filterwarnings('ignore')

# Initialize the Bayesian Network recommender
print("Initializing Bayesian Network Recommender...")
try:
    bn_recommender = BookRecommenderBN()
    print("✓ BN Recommender initialized successfully")
except Exception as e:
    print(f"Error initializing BN: {e}")
    bn_recommender = None

# Load books data
try:
    books = pd.read_csv("books_with_emotions.csv")
    print(f"✓ Loaded {len(books)} books")
except Exception as e:
    print(f"Error loading books: {e}")
    books = pd.DataFrame()

def recommend_books_safe(query, category, tone):
    """Safe book recommendation function with error handling"""
    try:
        if bn_recommender is None or len(books) == 0:
            return [("cover-not-found.jpg", "System not ready. Please check initialization.")]
        
        # Get BN recommendations
        bn_recs = bn_recommender.recommend_books(
            user_query=query,
            category_filter=category if category != "All" else None,
            emotion_sort=tone if tone != "All" else None,
            top_k=16
        )
        
        if len(bn_recs) == 0:
            return [("cover-not-found.jpg", "No recommendations found.")]
        
        results = []
        for i, (_, row) in enumerate(bn_recs.iterrows()):
            description = str(row.get("description", "") or "")
            truncated_desc = " ".join(description.split()[:30]) + "..."
            
            title = str(row.get("title", "Unknown Title"))
            authors = str(row.get("authors", "Unknown Author") or "Unknown Author")
            
            # Calculate Total Score = dl_score * (alpha * p + (1 - alpha))
            alpha = 0.7
            bn_prob = float(row.get('recommendation_prob', 0.5))
            # Placeholder DL score (position-based). Replace with actual semantic score when available.
            dl_score = max(0.1, 1.0 - (i * 0.05))
            total_score = dl_score * (alpha * bn_prob + (1 - alpha))
            score_text = f" [Total Score: {total_score:.2f}]"
            
            caption = f"{title} by {authors}{score_text}: {truncated_desc}"
            
            # Use a placeholder image
            img = "cover-not-found.jpg"
            
            results.append((img, caption))
        
        return results
        
    except Exception as e:
        print(f"Error in recommendation: {e}")
        return [("cover-not-found.jpg", f"Error: {str(e)}")]

def visualize_bn_safe():
    """Safe BN visualization with error handling"""
    try:
        if bn_recommender is None:
            return "cover-not-found.jpg"
        
        img_path = bn_recommender.visualize_network()
        return img_path if img_path else "cover-not-found.jpg"
    except Exception as e:
        print(f"Error in visualization: {e}")
        return "cover-not-found.jpg"

def show_cpt_summary_safe():
    """Safe CPT summary with error handling"""
    try:
        if bn_recommender is None:
            return "BN model not available"
        
        summary = bn_recommender.get_cpt_summary()
        return summary
    except Exception as e:
        return f"Error getting CPT summary: {e}"

# Get categories and tones safely
try:
    if len(books) > 0:
        categories = ["All"] + sorted(books["simple_categories"].dropna().unique().tolist())[:20]  # Limit to 20
        tones = ["All", "joy", "surprise", "anger", "fear", "sadness"]
    else:
        categories = ["All", "Fiction", "Non-fiction"]
        tones = ["All", "joy", "surprise", "anger", "fear", "sadness"]
except:
    categories = ["All", "Fiction", "Non-fiction"]
    tones = ["All", "joy", "surprise", "anger", "fear", "sadness"]

print(f"Categories: {len(categories)}")
print(f"Tones: {tones}")

# Create Gradio interface
with gr.Blocks(theme=gr.themes.Glass(), title="Book Recommendation System") as dashboard:
    gr.Markdown("# 📚 Hybrid DL-BN Book Recommendation System")
    gr.Markdown("This system combines Deep Learning semantic search with Bayesian Network personalization for book recommendations.")
    
    with gr.Tabs():
        with gr.TabItem("🔍 Book Recommendations"):
            gr.Markdown("## Get Personalized Book Recommendations")
            
            with gr.Row():
                user_query = gr.Textbox(
                    label="Describe what kind of book you're looking for:",
                    placeholder="e.g., A story about friendship and adventure",
                    lines=2
                )
                
            with gr.Row():
                category_dropdown = gr.Dropdown(
                    choices=categories,
                    label="Select a category:",
                    value="All"
                )
                tone_dropdown = gr.Dropdown(
                    choices=tones,
                    label="Select an emotional tone:",
                    value="All"
                )
                
            submit_button = gr.Button("🔍 Find Recommendations", variant="primary")
            
            gr.Markdown("## 📖 Recommended Books (Enhanced with Bayesian Networks)")
            output = gr.Gallery(
                label="Recommended books",
                columns=4,
                rows=4,
                height="auto"
            )
            
            submit_button.click(
                fn=recommend_books_safe,
                inputs=[user_query, category_dropdown, tone_dropdown],
                outputs=output
            )
        
        with gr.TabItem("🧠 Bayesian Network Visualization"):
            gr.Markdown("## Bayesian Network Model Structure")
            gr.Markdown("This shows the structure of the Bayesian Network used for personalized recommendations.")
            
            with gr.Row():
                visualize_button = gr.Button("📊 Visualize Bayesian Network", variant="secondary")
                cpt_button = gr.Button("📋 Show CPT Summary", variant="secondary")
            
            with gr.Row():
                visualization_output = gr.Image(
                    label="BN Graph",
                    type="filepath",
                    height=400
                )
                cpt_output = gr.Textbox(
                    label="Conditional Probability Tables (CPTs)",
                    lines=20,
                    max_lines=30
                )
            
            visualize_button.click(fn=visualize_bn_safe, inputs=[], outputs=visualization_output)
            cpt_button.click(fn=show_cpt_summary_safe, inputs=[], outputs=cpt_output)
        
        with gr.TabItem("ℹ️ System Information"):
            gr.Markdown("## System Overview")
            gr.Markdown("""
            ### 🏗️ Architecture
            - **Deep Learning Component**: Semantic similarity search using transformer embeddings
            - **Bayesian Network Component**: Probabilistic reasoning for personalization
            - **Hybrid Integration**: Combines DL scores with BN probabilities
            
            ### 🧠 Bayesian Network Features
            - **6 Nodes**: Sentiment, UserPreference, Genre_small, Popularity, ReadLength, Recommendation
            - **9 Edges**: Realistic dependencies between variables
            - **CPTs**: Conditional Probability Tables learned from data
            
            ### 📊 Key Metrics
            - **Books in Database**: 5,197 books
            - **Categories**: Multiple genres available
            - **Emotions**: 6 emotional dimensions (joy, surprise, anger, fear, sadness, neutral)
            - **BN Probabilities**: Range from 0.3 to 0.9 for realistic recommendations
            
            ### 🔧 Technical Details
            - **Model**: DiscreteBayesianNetwork with BDeu prior
            - **Inference**: Variable Elimination
            - **Training Data**: 1,540 examples (540 real + 1,000 synthetic)
            - **Integration**: Final Score = DL_Score × (α × BN_Probability + (1-α))
            """)

if __name__ == "__main__":
    print("Starting Working Gradio Dashboard...")
    print("The dashboard will be available at: http://localhost:7860")
    try:
        dashboard.launch(
            server_name="0.0.0.0",
            server_port=7860,
            share=False,
            show_error=True
        )
    except Exception as e:
        print(f"Error launching dashboard: {e}")
        print("Please check if port 7860 is available or try a different port.")
