# Bayesian Network Book Recommendation System - Review Summary

## Project Overview
This project implements a hybrid book recommendation system that combines Deep Learning (DL) for candidate generation with Bayesian Networks (BN) for probabilistic re-ranking and personalization.

## 1. System Architecture

### Deep Learning Component
- **Embedding Model**: all-MiniLM-L6-v2 transformer
- **Purpose**: Generate semantic similarity scores between user queries and books
- **Output**: Top-N candidates (e.g., N=50) with DL scores

### Bayesian Network Component
- **Structure**: 6 nodes, 9 edges
- **Nodes**: Sentiment, UserPreference, Genre_small, Popularity, ReadLength, Recommendation
- **Purpose**: Compute P(Recommendation=Yes | evidence) for personalization

### Hybrid Integration
- **Formula**: Final Score = DL_Score × (α × BN_Probability + (1-α))
- **α Parameter**: Controls BN influence (typically 0.7)
- **Output**: Re-ranked personalized recommendations

## 2. Bayesian Network Model

### Network Structure
```
Nodes: ['Sentiment', 'Recommendation', 'UserPreference', 'Genre_small', 'Popularity', 'ReadLength']
Edges: [
    ('Sentiment', 'Recommendation'),
    ('Sentiment', 'Genre_small'),
    ('UserPreference', 'Recommendation'),
    ('UserPreference', 'Genre_small'),
    ('UserPreference', 'Popularity'),
    ('UserPreference', 'ReadLength'),
    ('Genre_small', 'Recommendation'),
    ('Popularity', 'Recommendation'),
    ('ReadLength', 'Recommendation')
]
```

### Conditional Probability Tables (CPTs)
The BN generates CPTs for each variable showing conditional probabilities based on parent nodes. These tables capture:
- How sentiment affects recommendation probability
- How user preferences influence genre selection
- How book features (popularity, length) impact recommendations

## 3. Data Processing Pipeline

### Input Data
- **books_cleaned_bn.csv**: 5,199 books with features
- **user_preferences.csv**: 50 users with preference clusters
- **candidates_df.csv**: DL-generated candidates with scores

### Feature Engineering
- **Sentiment Analysis**: Positive/Neutral/Negative from book descriptions
- **User Clustering**: 4 preference types (GenreFan, AuthorLoyal, CasualReader, DiverseReader)
- **Book Categorization**: Genre, popularity buckets, read length categories

### Training Data
- **bn_data_balanced.csv**: 1,540 training examples
- **Synthetic Data**: Generated to balance sparse real interactions
- **Balanced Classes**: 70% positive, 30% negative recommendations

## 4. Key Results

### BN Inference Examples
1. **High Recommendation Case**:
   - Evidence: Positive sentiment, GenreFan, Fiction, High popularity
   - P(Recommendation=Yes) ≈ 0.85

2. **Low Recommendation Case**:
   - Evidence: Negative sentiment, CasualReader, Non-fiction, Low popularity
   - P(Recommendation=Yes) ≈ 0.25

### Re-ranking Demonstration
- DL scores provide semantic similarity
- BN probabilities add personalization
- Combined scores improve recommendation quality
- α parameter allows tuning BN influence

## 5. Files Created

### Core Model Files
- `fitted_bn.pkl`: Trained Bayesian Network model
- `bn_data_balanced.csv`: Balanced training data
- `embeddings_by_isbn.pkl`: Book embeddings for vector search

### Implementation Files
- `bn_build_and_fit.py`: BN model creation and training
- `bn_inference.py`: BN inference and testing
- `dl_bn_integration.py`: Hybrid system integration
- `evaluation.py`: Performance evaluation framework

### Data Files
- `candidates_df.csv`: DL-generated candidates
- `user_preferences.csv`: User preference clusters
- `books_cleaned_bn.csv`: Processed book data

## 6. Technical Implementation

### BN Training
- **Estimator**: BayesianEstimator with BDeu prior
- **Equivalent Sample Size**: 100 for smooth CPTs
- **Structure Learning**: Manual domain knowledge-based
- **Parameter Learning**: Maximum Likelihood with Bayesian smoothing

### Inference
- **Method**: Variable Elimination
- **Evidence**: User preferences + book features
- **Output**: P(Recommendation=Yes | evidence)

### Integration
- **Re-ranking**: Combines DL and BN scores
- **Personalization**: Uses user preference clusters
- **Explanation**: Generates reasoning for recommendations

## 7. Evaluation Metrics

### Planned Evaluation
- **Precision@K**: Fraction of relevant recommendations in top-K
- **Recall@K**: Fraction of relevant items retrieved
- **MRR**: Mean Reciprocal Rank
- **NDCG@K**: Normalized Discounted Cumulative Gain

### Baseline Comparison
- Pure DL approach (α=0)
- Pure BN approach (α=1)
- Hybrid approach (α=0.7)

## 8. Key Features for Review

✅ **Bayesian Network Implementation**
- 6-node network with realistic structure
- CPTs generated from training data
- Inference working with realistic probabilities

✅ **Data Processing**
- Sentiment analysis integration
- User preference clustering
- Book feature engineering

✅ **Hybrid Integration**
- DL-BN score combination
- Re-ranking demonstration
- Personalization through user preferences

✅ **System Components**
- Vector search for candidate generation
- BN inference for personalization
- Explanation generation capability

## 9. Next Steps for Full Implementation

1. **Complete Integration**: Connect all components in a single pipeline
2. **Evaluation**: Run comprehensive evaluation with test data
3. **Optimization**: Tune α parameter and BN structure
4. **UI Development**: Create user interface for recommendations
5. **Performance**: Optimize for real-time inference

## 10. Review Focus Areas

For the first review, the key deliverables are:

1. **BN Model**: Working Bayesian Network with CPTs
2. **Inference**: Realistic probability calculations
3. **Integration**: DL-BN score combination
4. **Data**: Processed datasets ready for training
5. **Demonstration**: Re-ranking examples

The system demonstrates the core concepts of hybrid recommendation systems combining semantic similarity (DL) with probabilistic reasoning (BN) for personalized book recommendations.
