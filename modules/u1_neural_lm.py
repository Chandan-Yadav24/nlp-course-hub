from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import numpy as np
import pandas as pd

st.title("Neural Language Model")

st.markdown("""
A Neural Language Model (NLM) is a type of language model based on neural networks, particularly recurrent neural networks (RNNs) or transformer-based architectures. NLMs are designed to learn the statistical properties of natural language data and generate text that is coherent and contextually relevant. Let's delve into the details of Neural Language Models:
""")

st.header("1. Architecture")

st.subheader("Recurrent Neural Networks (RNNs):")
st.markdown("""
* RNNs are a type of neural network architecture particularly well suited for sequence modeling tasks like language modeling. 
* In an RNN-based NLM, the network processes sequences of words sequentially, maintaining a hidden state that captures information from previous words in the sequence. 
* The hidden state is updated at each time step based on the current input word and the previous hidden state.
""")

image1_path = "assets/rnn_architecture.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Figure 2: Representation of RNN")
else:
    st.info("Image not found: assets/rnn_architecture.png")

st.subheader("Transformer-based Models:")
st.markdown("""
* Transformer-based models, such as the Transformer architecture introduced by Vaswani et al., have gained popularity in recent years for language modeling tasks. 
* Unlike RNNs, which process sequences sequentially, transformer-based models process all words in a sequence simultaneously through self-attention mechanisms. 
* This parallel processing allows transformer-based models to capture long-range dependencies more effectively compared to RNNs.
""")

image2_path = "assets/transformer_architecture.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Figure 3: Transformer model architecture")
else:
    st.info("Image not found: assets/transformer_architecture.png")


st.header("2. Word Embeddings")
st.markdown("""
### Dense Representations:
* NLMs typically represent words as dense vectors called word embeddings. 
* These embeddings capture semantic and syntactic similarities between words based on their context in the training data. 
* Word embeddings are learned during the training process and are adjusted based on the model's objective (e.g., minimizing the loss function).
""")

st.header("3. Training")
st.markdown("""
### Objective Function:
* NLMs are trained to maximize the likelihood of observing the training data. 
* This is typically done by minimizing a loss function that measures the difference between the predicted probability distribution over words and the actual distribution. 

### Back propagation:
* During training, the gradients of the loss function with respect to the model parameters (e.g., weights, biases) are computed using backpropagation. 
* These gradients are used to update the parameters of the model in the direction that minimizes the loss function, typically using optimization algorithms like stochastic gradient descent (SGD) or its variants.
""")

st.header("4. Prediction and Generation")
st.markdown("""
### Sampling:
* Once trained, NLMs can generate text by sampling from the predicted probability distribution over words at each time step. 
* Sampling techniques like greedy decoding or beam search are commonly used to generate text from NLMs. 

### Top-k Sampling:
* Top-k sampling is a sampling strategy that selects the top k most likely words according to the model's predicted probability distribution and samples from these k words. 
* This technique helps to avoid generating overly repetitive or deterministic text.
""")

st.header("5. Evaluation")
st.markdown("""
### Perplexity:
* Perplexity is a common evaluation metric for language models, measuring how well the model predicts a sample of text. 
* A lower perplexity value indicates better performance, as it reflects a lower level of uncertainty in the model's predictions. 

### Human Evaluation:
* Human evaluation involves having human judges assess the quality of generated text based on criteria such as fluency, coherence, and relevance. 
* While subjective, human evaluation provides valuable insights into the quality of the generated text.
""")

st.info("Thus, Neural Language Models are powerful tools for natural language processing tasks, capable of learning complex patterns and generating coherent and contextually relevant text. Understanding the architecture, training process, and evaluation methods of NLMs is essential for effectively applying them to various NLP tasks.")

st.divider()

st.header("💻 Interactive Practical: How an NLM Generates Text")
st.markdown("Let's look under the hood! Type a short phrase below, and we'll simulate how a Neural Language Model processes it step-by-step to predict the next word.")

with st.container(border=True):
    user_input = st.text_input("Enter a prompt:", value="The quick brown", placeholder="Type any sentence here...")
    
    if user_input.strip():
        tokens = user_input.split()
        
        # --- Step 1: Tokenization ---
        st.subheader("Step 1: Tokenization")
        st.markdown("First, the model breaks your text down into smaller pieces called **tokens** (usually words or subwords).")
        
        # Display tokens nicely
        cols = st.columns(len(tokens) if len(tokens) <= 6 else 6)
        for i, t in enumerate(tokens[:6]):
            cols[i].button(t, key=f"token_{i}")
        if len(tokens) > 6:
            st.write("...and more")
            
        # --- Step 2: Word Embeddings ---
        st.subheader("Step 2: Word Embeddings")
        st.markdown("Each token is converted into a list of numbers (a dense vector) so the neural network can understand its meaning. *(Mock values shown)*")
        
        # Generate mock embeddings consistently based on the text
        np.random.seed(len(user_input))
        with st.expander("View Embeddings"):
            for t in tokens[:4]: # Limit to avoid clutter
                mock_vector = [f"{np.random.uniform(-1, 1):.2f}" for _ in range(4)]
                st.code(f'"{t}" -> [{", ".join(mock_vector)}, ...]')
            if len(tokens) > 4:
                st.caption(f"...and {len(tokens)-4} more embeddings.")

        # --- Step 3: Neural Processing ---
        st.subheader("Step 3: Neural Processing")
        st.markdown("The network processes these vectors, passing them through its layers to update its **hidden state** and capture the context of your sentence.")
        
        st.info("🧠 **Processing...** Updating context... Understanding relationships between words...")

        # --- Step 4: Next Word Prediction ---
        st.subheader("Step 4: Next Word Prediction & Sampling")
        st.markdown("Based on the final context, the model predicts the probability of every possible next word in its vocabulary.")
        
        st.write("Adjust the slider to see how **Top-k Sampling** narrows down the choices!")
        k_val = st.slider("Select 'k' (How many top choices to consider):", min_value=1, max_value=10, value=3)
        
        # Generate deterministic but random-looking vocabulary and probabilities based on input
        # Reset seed based on characters in input so the same input yields the same predictions
        np.random.seed(sum(ord(c) for c in user_input))
        
        fun_vocab = ["fox", "dog", "idea", "robot", "pizza", "jumps", "runs", "sleeps", "code", "magic", "car", "apple", "galaxy", "hero", "student"]
        np.random.shuffle(fun_vocab)
        
        # Create fake probabilities that sum to 1
        probs = np.random.dirichlet(np.ones(10), size=1)[0]
        probs = np.sort(probs)[::-1] # Sort descending
        
        df = pd.DataFrame({
            "Word": fun_vocab[:10],
            "Probability": probs
        })
        
        # Select Top K
        top_k_df = df.head(k_val).copy()
        total_prob_k = top_k_df["Probability"].sum()
        top_k_df["Adjusted Probability"] = top_k_df["Probability"] / total_prob_k
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.write(f"**Top {k_val} Candidates**")
            st.dataframe(top_k_df.style.format({"Probability": "{:.1%}", "Adjusted Probability": "{:.1%}"}), use_container_width=True, hide_index=True)
            
        with col2:
            st.write("**Final Decision**")
            # Sample based on normalized probabilities
            sampled_word = np.random.choice(top_k_df["Word"], p=top_k_df["Adjusted Probability"])
            st.success(f"Sampled Next Word: **{sampled_word}**")
            st.markdown(f"**Generated output:**")
            st.info(f"{user_input} **{sampled_word}**")
            
            if k_val == 1:
                st.caption("With k=1 (Greedy Decoding), the model acts safely and always picks the #1 most probable word.")
            else:
                st.caption(f"With k={k_val}, the model samples dynamically from the top {k_val} choices. This introduces creativity and prevents the text from becoming repetitive!")
    else:
        st.warning("Please enter some text to see the model in action!")
