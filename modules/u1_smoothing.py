from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Smoothing (Basic Techniques)")

st.markdown("""
Smoothing is a technique used in natural language processing (NLP) to address the issue of **data sparsity** in statistical language models, particularly in the context of N-gram models. 

Data sparsity occurs when certain N-grams (sequences of N words or characters) appear in the test data but not in the training data, leading to zero probabilities for those N-grams during probability estimation. Smoothing techniques adjust the probability estimates to handle unseen N-grams and improve the robustness of the language model.
""")

image1_path = "assets/smoothing_laplace.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Concept of Smoothing: Adjusting Probabilities for Unseen Data")

st.markdown("""
Here's an overview of some basic smoothing techniques used in NLP:

### 1. Add-One (Laplace) Smoothing
In add-one smoothing, also known as Laplace smoothing, a count of 1 is added to every observed count in the training data before probability estimation. This ensures that no N-gram has zero probability, even if it did not occur in the training data.

**Probability Estimation with Add-One Smoothing:**
$$P(w_i | w_{i-1}) = \\frac{Count(w_{i-1}, w_i) + 1}{Count(w_{i-1}) + V}$$

Where:
* $Count(w_{i-1}, w_i)$ is the observed count of the N-gram $w_{i-1}, w_i$ in the training data.
* $Count(w_{i-1})$ is the observed count of the context $w_{i-1}$ in the training data.
* $V$ is the vocabulary size, i.e., the total number of unique words in the training data.

### 2. Add-k Smoothing
Add-k smoothing is a generalization of add-one smoothing, where a constant $k$ (typically small, e.g., 0.1, 0.5) is added to each count before probability estimation. This allows for more flexibility in adjusting the smoothing level.

**Probability Estimation with Add-k Smoothing:**
$$P(w_i | w_{i-1}) = \\frac{Count(w_{i-1}, w_i) + k}{Count(w_{i-1}) + k \\times V}$$
""")

image2_path = "assets/smoothing_interpolation.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Interpolation and Backoff")

st.markdown("""
### 3. Good-Turing Smoothing
Good-Turing smoothing estimates the probabilities of unseen N-grams based on the observed counts of N-grams with low frequencies. It estimates the probability of an unseen N-gram by extrapolating from the observed frequencies of N-grams with similar counts.

### 4. Interpolation
Interpolation combines probabilities from higher-order N-gram models with probabilities from lower-order N-gram models to address data sparsity issues. It assigns non-zero probabilities to unseen N-grams by smoothing over the probabilities from multiple lower-order models.

### 5. Backoff
Backoff is a simplified version of interpolation where, if an N-gram has zero probability, the model backs off to a lower-order N-gram model to estimate its probability. It is similar to interpolation but uses only one lower-order model instead of combining probabilities from multiple models.

> **Conclusion**: Smoothing techniques are essential for improving the performance of statistical language models, especially in handling data sparsity issues. By adjusting probability estimates for unseen N-grams, smoothing helps to produce more robust and reliable language models that generalize well to unseen data. Different smoothing techniques offer varying levels of complexity and effectiveness, and the choice of smoothing technique depends on the specific requirements of the NLP task at hand.
""")

st.divider()

st.header("💻 Interactive Practical: Add-One (Laplace) Smoothing")
st.markdown("Let's see how Laplace smoothing fixes the zero-probability problem. Imagine a training corpus with a vocabulary of 5 unique words ($V=5$). We want to calculate the probability of the word `apple` given the preceding word `eat`.")

with st.container(border=True):
    vocab_size = st.number_input("Vocabulary Size (V):", min_value=1, value=5)
    
    col1, col2 = st.columns(2)
    with col1:
        context_count = st.number_input("Count of context word ('eat'):", min_value=1, value=10)
    with col2:
        ngram_count = st.number_input("Count of N-gram ('eat apple'):", min_value=0, value=0)
        
    st.write("---")
    
    # Calculate without smoothing
    prob_no_smoothing = ngram_count / context_count
    
    # Calculate with Laplace (Add-One)
    prob_laplace = (ngram_count + 1) / (context_count + vocab_size)
    
    col3, col4 = st.columns(2)
    with col3:
        st.subheader("Without Smoothing")
        st.metric(label="Probability", value=f"{prob_no_smoothing:.4f}")
        if prob_no_smoothing == 0:
            st.error("Zero Probability Problem! (The model thinks this sequence is impossible.)")
        else:
            st.success("Valid Probability.")
            
    with col4:
        st.subheader("With Laplace Smoothing")
        st.metric(label="Probability", value=f"{prob_laplace:.4f}")
        st.success("Even unseen words get a small non-zero probability!")
