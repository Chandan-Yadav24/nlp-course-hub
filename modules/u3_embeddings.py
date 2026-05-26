from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Embeddings from Prediction")

st.markdown("""
### Overview of Predictive Models for Word Embeddings
Predictive models generate word embeddings by learning from massive text corpora. Instead of counting co-occurrences in a matrix (like LSA), these models use shallow neural networks to learn vectors by actively *predicting* words.

These models aim to place similar words closer together in the vector space, capturing meaningful semantic relationships. The two main architectures are **Skip-Gram** and **Continuous Bag of Words (CBOW)**.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Skip-Gram Model")
    st.markdown("""
    **Skip-Gram** predicts the surrounding *context words* given a single *target word*.
    
    For example, given the sentence *"The cat sat on the mat"*:
    If the target word is **"sat"**, Skip-Gram tries to predict `("The", "cat", "on", "the", "mat")`.
    
    ### Training Mechanism
    * Uses a neural network with **one hidden layer**.
    * Takes a **one-hot encoded** word as input and outputs probability scores for the context words.
    * Uses techniques like *negative sampling* or *hierarchical softmax* to optimize training mathematically.
    * Adjusts the internal word vectors (weights) to maximize the probability of correctly predicting the context.
    
    ### Applications
    * **Word similarity tasks:** Excels at finding relationships (e.g., "king" is close to "queen").
    * **Machine translation:** Maps words with similar meanings across languages.
    * **Sentiment analysis & Chatbots.**
    
    *(Note: Skip-gram handles rare words better than CBOW!)*
    """)

with col2:
    st.header("2. Continuous Bag of Words (CBOW)")
    st.markdown("""
    **CBOW** is the exact opposite of Skip-Gram—it predicts a single *target word* given its surrounding *context words*.
    
    For example, given the sentence *"The cat sat on the mat"*:
    If the input words are `("The", "cat", "on", "the", "mat")`, the model predicts **"sat"**.
    
    ### Training Mechanism
    * Also uses a neural network with **one hidden layer**.
    * Takes **multiple one-hot encoded** context words as input, averages them, and predicts the missing target word.
    * Adjusts word vectors to maximize the probability of predicting that correct central word.
    
    ### Applications
    * **Text classification:** Fast and efficient for spam detection and sentiment analysis.
    * **Search engines:** Improves keyword search by finding similar contextual words.
    * **Speech recognition & Question-answering systems.**
    
    *(Note: CBOW works well for common words and requires less training data than Skip-Gram!)*
    """)

st.divider()

st.header("💻 Interactive Practical: Neural Embedding Training Simulator")
st.markdown("Let's simulate the training process of a predictive embedding model! Choose an architecture and watch the neural network 'learn' to adjust its weights over several epochs to minimize the Loss.")

with st.container(border=True):
    col3, col4 = st.columns(2)
    
    with col3:
        arch = st.radio("Select Architecture to Train:", ["Skip-Gram (Predict Context)", "CBOW (Predict Target)"])
    
    with col4:
        st.write("Training Sentence:")
        st.code("The cat sat on the mat")
        
    if st.button("Start Neural Training", use_container_width=True):
        st.write("---")
        st.write(f"### Training {arch[:9]} Model...")
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        loss_text = st.empty()
        
        # Mock training loop
        mock_loss = 4.8532
        
        for epoch in range(1, 11):
            time.sleep(0.4) # Simulate computation
            progress_bar.progress(epoch / 10)
            
            # Decrease loss logarithmically
            mock_loss = mock_loss * 0.75
            
            if arch.startswith("Skip"):
                status = f"Epoch {epoch}/10 | Input: [sat] -> Predicting: [The, cat, on, the, mat]"
            else:
                status = f"Epoch {epoch}/10 | Input: [The, cat, on, the, mat] -> Predicting: [sat]"
                
            status_text.markdown(f"**{status}**")
            loss_text.markdown(f"**Current Loss:** `{mock_loss:.4f}`")
            
        st.success("Training Complete! The hidden layer weights have now been extracted and saved as your dense Word Embeddings!")
