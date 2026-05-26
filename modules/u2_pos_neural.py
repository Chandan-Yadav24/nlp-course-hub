from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import numpy as np
import pandas as pd

st.title("Introduction to POS Tagging using Neural Models")

st.markdown("""
Part-of-speech (POS) tagging using **Neural Models** is a modern approach in NLP that leverages neural networks to automatically learn the mapping between words and their corresponding parts of speech. 

Unlike traditional rule-based or statistical methods (like HMMs), neural POS tagging models can capture complex patterns and long-range dependencies in language data, leading to improved accuracy and generalization.
""")

image1_path = "assets/pos_neural_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Architecture of a Neural Network for POS Tagging")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Neural Network Architecture")
    st.markdown("""
    * **Embedding Layer:** Input words are converted into dense *word embeddings* (using Word2Vec, GloVe, etc.). These vectors capture semantic similarities between words.
    * **Recurrent or Convolutional Layers:** The embeddings are passed through RNNs, LSTMs, GRUs, CNNs, or Transformers. This layer captures the contextual information and dependencies between words in the sequence.
    * **Output Layer:** A final fully-connected layer ending in a *Softmax* activation. It outputs a probability distribution over all possible POS tags for each word.
    """)
    
    st.header("2. Training")
    st.markdown("""
    * **Supervised Learning:** The model is trained on labeled datasets where each word is manually annotated with its correct POS tag.
    * **Loss Function:** It minimizes a loss function like *cross-entropy loss*, measuring the difference between predicted probabilities and the true tag.
    * **Backpropagation:** Gradients are computed, and parameters are updated using optimizers like SGD or Adam.
    """)

with col2:
    st.header("3. Inference")
    st.markdown("""
    * **Prediction:** The trained model predicts tags for new, unseen sentences.
    * **Forward Pass:** The input sentence is tokenized, converted into embeddings, and fed through the network.
    * **Output:** The model outputs a probability distribution for each word.
    * **Tag Selection:** The highest probability in the output distribution is selected as the final POS tag.
    """)
    
    st.header("4. Evaluation")
    st.markdown("""
    * **Metrics:** Performance is evaluated using Accuracy, Precision, Recall, and F1-Score by comparing predictions with ground truth labels on a test dataset.
    """)

st.info("Neural POS tagging models have demonstrated state-of-the-art performance across various languages and domains. Furthermore, their architecture can be easily adapted for other sequence labeling tasks, such as Named Entity Recognition (NER), simply by modifying the output layer and training data!")

st.divider()

st.header("💻 Interactive Practical: Neural Architecture Simulator")
st.markdown("Enter a word below to simulate what happens inside a Neural POS Tagger during the **Inference (Forward Pass)** phase. Watch how the word is transformed into an embedding, passed through an LSTM hidden state, and finally converted into POS probabilities via Softmax!")

with st.container(border=True):
    user_word = st.text_input("Enter a single word to pass through the Neural Network:", value="running")
    
    if st.button("Run Forward Pass"):
        if user_word:
            # Fixed random seed based on word length so UI is deterministic for a given word length
            np.random.seed(len(user_word)) 
            
            # Step 1: Mock Embedding (Size 5)
            embedding = np.random.uniform(-1, 1, 5)
            
            # Step 2: Mock LSTM Hidden State (Size 4) - transformed from embedding
            W_lstm = np.random.uniform(-0.5, 0.5, (4, 5))
            hidden_state = np.tanh(np.dot(W_lstm, embedding))
            
            # Step 3: Mock Softmax Output (Size 4 for 4 POS Tags)
            W_out = np.random.uniform(-1, 1, (4, 4))
            logits = np.dot(W_out, hidden_state)
            
            # If word is a common verb, bias it for educational purpose
            if user_word.lower() in ["running", "eating", "jumped", "saw"]:
                logits[1] += 2.0 # Bias towards Verb
            elif user_word.lower() in ["cat", "dog", "computer", "city"]:
                logits[0] += 2.0 # Bias towards Noun
                
            exp_logits = np.exp(logits)
            softmax_probs = exp_logits / np.sum(exp_logits)
            
            tags = ["Noun (NN)", "Verb (VB)", "Adjective (JJ)", "Adverb (RB)"]
            
            st.write("---")
            col3, col4, col5 = st.columns(3)
            
            with col3:
                st.subheader("1. Embedding Layer")
                st.caption("Dense vector representation of the word.")
                st.dataframe(pd.DataFrame(embedding, columns=["Value"]), use_container_width=True)
                
            with col4:
                st.subheader("2. LSTM Layer")
                st.caption("Contextual hidden state representation.")
                st.dataframe(pd.DataFrame(hidden_state, columns=["Activation"]), use_container_width=True)
                
            with col5:
                st.subheader("3. Softmax Output")
                st.caption("Final probability distribution over tags.")
                prob_df = pd.DataFrame({"Tag": tags, "Probability": softmax_probs})
                st.dataframe(prob_df, use_container_width=True, hide_index=True)
                
            best_tag_idx = np.argmax(softmax_probs)
            st.success(f"**Final Prediction:** The Neural Network predicts that '{user_word}' is a **{tags[best_tag_idx]}** with {softmax_probs[best_tag_idx]:.1%} confidence.")
            
        else:
            st.warning("Please enter a word.")
