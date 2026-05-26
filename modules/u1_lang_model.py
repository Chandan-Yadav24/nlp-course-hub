from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import nltk
from nltk import bigrams
from nltk.probability import ConditionalFreqDist
from nltk.tokenize import word_tokenize



st.title("Language Modelling in NLP")

st.markdown("""
### 📑 Index
* [1. Definition](#definition)
* [2. Key Applications](#applications)
* [3. Types of Language Models](#types-of-language-models)
* [4. Evaluation](#evaluation)
* [💻 **Interactive Practical: N-Gram Next Word Prediction**](#interactive-practical)
""")

st.divider()

image_path = "assets/nlp_language_modelling.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="Predicting the probability of word sequences mathematically")

st.markdown("Language modeling is a fundamental task in natural language processing (NLP) that involves predicting the probability of a sequence of words or characters occurring in a given context. The goal of language modeling is to capture the statistical regularities and patterns present in natural language text.")

st.markdown('<a id="definition"></a>', unsafe_allow_html=True)
st.header("1. Definition")
with st.container(border=True):
    st.markdown("""
    Language modeling is the process of estimating the probability distribution over sequences of words (or characters) in a language. 
    
    Given a sequence of words $w_1, w_2, ..., w_n$, a language model computes the probability $P(w_1, w_2, ..., w_n)$ of observing that sequence. 
    """)

st.markdown('<a id="applications"></a>', unsafe_allow_html=True)
st.header("2. Applications")
with st.container(border=True):
    st.markdown("""
    * **Speech Recognition:** Language models help in recognizing spoken language by predicting the most likely sequence of words given an input audio signal.
    * **Machine Translation:** Language models play a crucial role in machine translation systems by generating fluent and coherent translations from one language to another.
    * **Text Generation:** Language models are used to generate human-like text for various purposes, including dialogue systems, chatbots, and creative writing.
    * **Spell Correction:** Language models can help in spell correction by identifying and suggesting the most likely correction for misspelled words based on their context.
    * **Summarization and Parsing:** Language models assist in tasks such as text summarization, parsing, and syntactic analysis by providing insights into the structure and coherence of text.
    """)

st.markdown('<a id="types-of-language-models"></a>', unsafe_allow_html=True)
st.header("3. Types of Language Models")
with st.container(border=True):
    st.markdown("""
    * **N-gram Models:** N-gram models estimate the probability of a word based on the previous $n-1$ words in the sequence. They are simple and efficient but suffer from the data sparsity problem for large values of $n$.
    * **Neural Language Models:** Neural language models, such as recurrent neural networks (RNNs), long short-term memory (LSTM) networks, and transformer-based models (e.g., GPT, BERT), use neural networks to learn complex patterns and dependencies in text data. These models have achieved state-of-the-art performance in various NLP tasks.
    * **Statistical Language Models:** Statistical language models use probabilistic models, such as hidden Markov models (HMMs) and conditional random fields (CRFs), to estimate the probability of word sequences based on observed data.
    """)

st.markdown('<a id="evaluation"></a>', unsafe_allow_html=True)
st.header("4. Evaluation")
with st.container(border=True):
    st.markdown("""
    Language models are evaluated based on their ability to predict the next word in a sequence or to generate coherent text. 
    
    Common evaluation metrics include **perplexity**, which measures the uncertainty of a language model, and qualitative assessment by human judges. 
    """)

st.info("💡 Language modeling is a foundational task in NLP and forms the basis for many other advanced NLP applications and techniques. As NLP research progresses, more sophisticated language models are continually being developed to better capture the complexities of natural language.")

st.divider()

st.markdown('<a id="interactive-practical"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: N-Gram Next Word Prediction")
st.markdown("""
Let's see an **N-gram Model** in action! We have trained a very tiny Language Model (Bigram) on a few sentences about AI. 

When you type a word, the Language Model will look at its statistical probability distribution to predict what the most likely **next word** will be!
""")

with st.container(border=True):
    st.markdown("**Step 1: Train the Language Model**")
    default_corpus = "I love learning about natural language processing. I love building AI models. AI models are predicting the future. The future of natural language processing is bright."
    user_corpus = st.text_area("Enter a training corpus (type a few sentences here):", value=default_corpus, height=100)
    
    st.markdown("**Step 2: Test the Language Model**")
    word_input = st.text_input("Enter a word that exists in your corpus above to predict what comes next:", value="ai").lower().strip()
    
    if st.button("Predict Next Word"):
        if not user_corpus or not word_input:
            st.warning("Please provide both a training corpus and a starting word.")
        else:
            # Dynamically train the bigram model on the user's text
            tokens = word_tokenize(user_corpus.lower())
            bgs = list(bigrams(tokens))
            cfd = ConditionalFreqDist(bgs)
            
            predictions = cfd[word_input]
            
            if predictions:
                st.success(f"Predictions found based on your custom training data!")
                
                # Display predictions and counts
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(label=f"Most Probable Next Word:", value=predictions.max())
                
                with col2:
                    st.write("**Full Probability Distribution:**")
                    prob_data = [{"Next Word": word, "Frequency (Count)": count} for word, count in predictions.items()]
                    st.dataframe(prob_data, hide_index=True, use_container_width=True)
            else:
                st.error(f"The word '{word_input}' was not found in the training corpus, or it only appears at the very end with no word following it. Try a different word!")
