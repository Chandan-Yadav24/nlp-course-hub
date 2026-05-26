from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import nltk
from nltk.tokenize import word_tokenize
from nltk.util import ngrams
import math
import numpy as np

# Streamlit caching to avoid downloading NLTK data on every rerun
@st.cache_resource
def download_nltk_data():
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)

download_nltk_data()

st.title("Interactive NLP Practicals")
st.markdown("Explore core NLP concepts with interactive code execution. Below you can see the code, modify the inputs, and view the outputs in real-time.")

# --- 1. Tokenization ---
st.header("1. Tokenization")
st.markdown("Tokenization is the process of breaking text into smaller units (tokens).")
tok_input = st.text_area("Enter text to tokenize:", value="Natural Language Processing is fascinating! Let's tokenize this.", key="tok_input")
st.code('''import nltk
from nltk.tokenize import word_tokenize

text = user_input
tokens = word_tokenize(text)
print(tokens)
''', language="python")

if st.button("Run Tokenization"):
    if tok_input:
        tokens = word_tokenize(tok_input)
        st.success("Output:")
        st.write(tokens)
    else:
        st.warning("Please enter text.")

st.divider()

# --- 2. N-Grams ---
st.header("2. N-Grams")
st.markdown("N-Grams are contiguous sequences of *n* items from a given sample of text.")
ngram_input = st.text_area("Enter text for N-Grams:", value="The quick brown fox jumps over the lazy dog.", key="ngram_input")
n_val = st.slider("Select N for N-Grams:", min_value=2, max_value=5, value=2)

st.code(f'''from nltk.tokenize import word_tokenize
from nltk.util import ngrams

text = user_input
tokens = word_tokenize(text)
n_grams = list(ngrams(tokens, {n_val}))
print([" ".join(gram) for gram in n_grams])
''', language="python")

if st.button("Generate N-Grams"):
    if ngram_input:
        tokens = word_tokenize(ngram_input)
        n_grams = list(ngrams(tokens, n_val))
        st.success("Output:")
        st.write([" ".join(gram) for gram in n_grams])
    else:
        st.warning("Please enter text.")

st.divider()

# --- 3. Perplexity ---
st.header("3. Perplexity")
st.markdown("Perplexity measures how well a probability distribution or model predicts a sample. Lower perplexity is better. We will calculate perplexity given a sequence of word probabilities.")

perp_input = st.text_input("Enter a sequence of probabilities (comma-separated, between 0 and 1):", value="0.2, 0.5, 0.1, 0.8", key="perp_input")

st.code('''import math

probabilities = user_input_list
N = len(probabilities)

# Calculate cross-entropy
cross_entropy = - (1 / N) * sum(math.log2(p) for p in probabilities)

# Calculate perplexity
perplexity = 2 ** cross_entropy
print(f"Perplexity: {perplexity}")
''', language="python")

if st.button("Calculate Perplexity"):
    try:
        probs = [float(p.strip()) for p in perp_input.split(",")]
        if any(p <= 0 or p > 1 for p in probs):
            st.error("Probabilities must be strictly greater than 0 and less than or equal to 1.")
        else:
            N = len(probs)
            cross_entropy = - (1 / N) * sum(math.log2(p) for p in probs)
            perplexity = 2 ** cross_entropy
            st.success("Output:")
            st.write(f"**Cross-Entropy:** {cross_entropy:.4f}")
            st.write(f"**Perplexity:** {perplexity:.4f}")
    except ValueError:
        st.error("Please enter valid comma-separated numbers.")

st.divider()

# --- 4. Neural Language Models ---
st.header("4. Neural Language Models (NLM)")
st.markdown("Let's simulate a simple Neural Network forward pass for word prediction. Given an input vector (embedding), we multiply it by a weight matrix and apply a Softmax function to get next-word probabilities.")

nlm_input1 = st.text_input("Enter a 3-dimensional input embedding (comma-separated):", value="0.5, -0.2, 0.1", key="nlm_input")

st.code('''import numpy as np

# Input embedding
x = np.array(user_input_vector) 

# Mock weight matrix (vocab size 4 x embedding size 3)
W = np.random.randn(4, 3) 

# Forward pass (logits)
z = np.dot(W, x)

# Softmax activation to get probabilities
probs = np.exp(z) / np.sum(np.exp(z))
print(probs)
''', language="python")

if st.button("Run NLM Simulation"):
    try:
        x_vals = [float(val.strip()) for val in nlm_input1.split(",")]
        if len(x_vals) != 3:
            st.error("Please enter exactly 3 numbers.")
        else:
            vocab = ["NLP", "is", "awesome", "fun"]
            x = np.array(x_vals)
            
            # Fixed seed for reproducibility so the UI doesn't jump crazily
            np.random.seed(42)
            W = np.random.randn(4, 3) 
            
            # Forward pass
            z = np.dot(W, x)
            probs = np.exp(z) / np.sum(np.exp(z))
            
            st.success("Output (Next Word Probabilities):")
            for word, prob in zip(vocab, probs):
                st.write(f"- **{word}**: {prob:.2%}")
                
            best_word = vocab[np.argmax(probs)]
            st.info(f"Based on the highest probability, the model predicts the next word is: **{best_word}**")
            
    except ValueError:
         st.error("Please enter valid comma-separated numbers.")
