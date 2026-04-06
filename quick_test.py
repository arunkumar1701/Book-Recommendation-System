print("="*50)
print("BOOK RECOMMENDATION SYSTEM - QUICK TEST")
print("="*50)

try:
    print("1. Testing imports...")
    import pandas as pd
    import numpy as np
    import pickle
    print("✓ Basic imports successful")
    
    print("\n2. Testing BN model...")
    with open('fitted_bn.pkl', 'rb') as f:
        model = pickle.load(f)
    print(f"✓ BN model loaded: {len(model.nodes())} nodes, {len(model.edges())} edges")
    
    print("\n3. Testing data files...")
    books_df = pd.read_csv('books_with_emotions.csv')
    print(f"✓ Books data: {len(books_df)} books")
    
    bn_data = pd.read_csv('bn_data_balanced.csv')
    print(f"✓ BN training data: {len(bn_data)} examples")
    
    print("\n4. Testing BN inference...")
    from pgmpy.inference import VariableElimination
    infer = VariableElimination(model)
    
    evidence = {
        'Sentiment': 'Positive',
        'UserPreference': 'GenreFan',
        'Genre_small': 'Fiction',
        'Popularity': 'High',
        'ReadLength': 'medium'
    }
    
    result = infer.query(variables=['Recommendation'], evidence=evidence)
    prob = result.values[0]
    print(f"✓ BN inference working: P(Recommendation=Yes) = {prob:.4f}")
    
    print("\n5. Testing BookRecommenderBN class...")
    from bayesian_network import BookRecommenderBN
    bn_recommender = BookRecommenderBN()
    print("✓ BookRecommenderBN initialized")
    
    print("\n6. Testing Gradio...")
    import gradio as gr
    print(f"✓ Gradio version: {gr.__version__}")
    
    print("\n" + "="*50)
    print("🎉 ALL TESTS PASSED! SYSTEM READY!")
    print("="*50)
    print("\nTo run the dashboard:")
    print("python simple_dashboard.py")
    print("\nDashboard will be available at: http://localhost:7860")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
