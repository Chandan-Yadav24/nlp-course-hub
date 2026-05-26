from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
from nltk.tokenize import word_tokenize
from nltk import ngrams

st.title("Simple N-Gram Model")

image1_path = "assets/ngram_diagram.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="N-Gram Word Prediction Diagram")

st.markdown("""
A simple N-gram model is a basic statistical language model used in natural language processing (NLP) to predict the likelihood of a word (or character) given its context, typically defined by the preceding N-1 words (or characters). Let's break down how a simple N-gram model works:

### Training:
**1. Data Collection:** The first step in training a simple N-gram model is to collect a corpus of text data. This corpus can be a collection of documents, sentences, or any other text source.

**2. Preprocessing:** Before training the model, the text data undergoes preprocessing steps such as tokenization, where the text is split into individual words or characters, and optionally, lowercasing and removing punctuation.
""")

image2_path = "assets/ngram_tokenization.png"
if os.path.exists(image2_path):
    st.image(image2_path, use_container_width=True, caption="Tokenization and Sequence Splitting")

st.markdown("""
**3. N-gram Counting:** Once the text data is preprocessed, the model counts the occurrences of each N-gram (sequence of N words or characters) in the corpus. For example, in a bigram model (N=2), it counts pairs of consecutive words.

**4. Probability Estimation:** Using these counts, the model estimates the conditional probability of observing the next word (or character) given its context (the preceding N-1 words or characters). For example, in a bigram model, the probability $P(w_i | w_{i-1})$ of observing word $w_i$ given its preceding word $w_{i-1}$ is calculated as:
$$P(w_i | w_{i-1}) = \\frac{Count(w_{i-1}, w_i)}{Count(w_{i-1})}$$

### Prediction:
During prediction, the simple N-gram model uses these conditional probabilities to predict the next word or character in a sequence based on the preceding N-1 words or characters. For example, given a sequence of words $w_1, w_2, ..., w_{n-1}$, the model predicts the most likely next word $w_n$ based on the preceding $n-1$ words.

### Example:
Let's illustrate with a simple example using a bigram model (N=2) trained on the following text:
> *"I like to eat pizza. Pizza is delicious. I eat pizza every day."*

For simplicity, let's assume the text has been tokenized into words, and we want to predict the next word given the preceding word.

The bigram counts are:
* `Count("I like") = 1`
* `Count("like to") = 1`
* `Count("to eat") = 1`
* `Count("eat pizza") = 2`
* `Count("pizza Pizza") = 1`
* `Count("Pizza is") = 1`
* `Count("is delicious") = 1`
* `Count("delicious I") = 1`
* `Count("I eat") = 1`
* `Count("pizza every") = 1`
* `Count("every day") = 1`

Using these counts, we can calculate the conditional probabilities of observing the next word given its context. For example:
During prediction, if the model encounters the context "eat", it would predict "pizza" with the highest probability.

### Limitations:
Simple N-gram models have limitations, including:
* Data sparsity issues, especially for larger values of N.
* Inability to capture long-range dependencies and context beyond the N-gram.
* Limited generalization to unseen words or contexts.

Despite these limitations, simple N-gram models are widely used in NLP due to their simplicity, efficiency, and effectiveness in various tasks such as spell checking, language modeling, and text generation.
""")

st.divider()

st.header("💻 Interactive Practical: N-Gram Extractor")
st.markdown("Try generating your own N-grams from any text. Select the value of $N$ (e.g., 2 for Bigrams, 3 for Trigrams) and see how the text is split into sequences!")

with st.container(border=True):
    user_input = st.text_input("Enter a sentence to generate N-grams:", "Natural Language Processing is amazing and I love learning about N-grams.")
    n_value = st.slider("Select N (N-gram size):", min_value=1, max_value=5, value=2)
    
    if st.button("Generate N-grams"):
        if user_input:
            tokens = word_tokenize(user_input.lower())
            generated_ngrams = list(ngrams(tokens, n_value))
            
            st.success(f"Generated {len(generated_ngrams)} {n_value}-grams:")
            
            # Format nicely
            for i, gram in enumerate(generated_ngrams):
                st.write(f"{i+1}. `{' '.join(gram)}`")
        else:
            st.warning("Please enter some text to process.")
