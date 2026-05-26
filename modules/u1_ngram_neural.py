from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import random
from nltk import bigrams
from nltk.probability import ConditionalFreqDist
from nltk.tokenize import word_tokenize

st.title("N-Gram vs Neural Language Models")

st.markdown("""
### 📑 Index
* [1. N-gram Models](#n-gram-models)
* [2. Neural Language Models (NLMs)](#neural-language-models-nlms)
* [3. Language Modeling with N-grams](#language-modeling-with-n-grams)
* [💻 **Interactive Practical: N-Gram Text Generation**](#interactive-practical)
""")

st.divider()

image_path = "assets/nlp_ngram_vs_neural.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="N-Grams (Local Linking) vs Neural Models (Deep Context Representation)")

st.markdown("Let's delve into both **N-gram models** and **Neural Language Models (NLMs)** to understand how AI learns to predict and generate language.")

st.markdown('<a id="n-gram-models"></a>', unsafe_allow_html=True)
st.header("1. N-gram Models")
with st.container(border=True):
    st.markdown("""
    N-gram models are a type of probabilistic language model used in NLP to predict the likelihood of a word given its context, which is typically defined as the preceding $N-1$ words. 
    
    ### How N-gram Models Work:
    1. **Training:** To build an N-gram model, you start with a corpus of text data. The model then counts the frequency of each N-gram (sequence of N words) in the corpus. 
    2. **Probability Estimation:** Using these counts, the model estimates the probability of observing the next word in a sequence given its context. For example, in a bigram model ($N = 2$), the probability of observing word $w_i$ given its preceding word $w_{i-1}$ is calculated as: $P(w_i | w_{i-1}) = \\frac{count(w_{i-1}, w_i)}{count(w_{i-1})}$
    3. **Prediction:** During prediction, the model uses these probability estimates to predict the next word in a sequence. For example, given a sequence of words $w_1, w_2, ..., w_{n-1}$, the model predicts the most likely word $w_n$ based on the preceding $n-1$ words. 
    
    ### Limitations
    * **Data Sparsity:** N-gram models suffer from data sparsity, especially for larger values of N. As N increases, the number of unique N-grams in the training data decreases, leading to sparse data and unreliable probability estimates. 
    * **Limited Context:** N-gram models only consider a fixed-size context ($N-1$ words) for prediction. This limitation restricts their ability to capture long-range dependencies and context beyond the immediate N-gram. 
    """)

st.markdown('<a id="neural-language-models-nlms"></a>', unsafe_allow_html=True)
st.header("2. Neural Language Models (NLMs)")
with st.container(border=True):
    st.markdown("""
    Neural Language Models (NLMs) are a type of language model based on neural networks, particularly recurrent neural networks (RNNs) or transformer-based architectures. 
    
    ### How Neural Language Models Work:
    1. **Word Embeddings:** NLMs typically represent words as dense vectors called word embeddings. These embeddings capture semantic and syntactic similarities between words based on their context in the training data. 
    2. **Recurrent Neural Networks (RNNs):** In RNN-based NLMs, the model processes sequences of words sequentially, maintaining a hidden state that captures information from previous words in the sequence. 
    3. **Training:** During training, the NLM learns to predict the next word in a sequence given the preceding words. This is done by minimizing a loss function that measures the difference between the predicted probability distribution over words and the actual distribution. 
    4. **Generation:** Once trained, the NLM can generate text by sampling from the predicted probability distribution over words at each time step. Techniques like beam search or sampling from the distribution are commonly used for text generation. 
    
    ### Advantages
    * **Long-range Dependencies:** NLMs can capture long-range dependencies and context in text data, allowing them to generate more coherent and contextually relevant text compared to N-gram models. 
    * **Representation Learning:** NLMs learn distributed representations of words (embeddings) that capture semantic and syntactic similarities, enabling them to generalize better to unseen words and contexts. 
    
    ### Challenges
    * **Training Complexity:** Training NLMs can be computationally intensive, especially for large datasets and complex architectures. 
    * **Overfitting:** NLMs are prone to overfitting, particularly when trained on limited data. Techniques like dropout regularization and early stopping are used to mitigate this issue. 
    """)

st.markdown('<a id="language-modeling-with-n-grams"></a>', unsafe_allow_html=True)
st.header("3. Language Modeling with N-grams")
with st.container(border=True):
    st.markdown("""
    Language modeling with N-grams involves training an N-gram model on a corpus of text data and using it to predict the likelihood of word sequences. These models are often used in various NLP tasks, including speech recognition, machine translation, and spelling correction. 
    
    ### Steps in Language Modeling with N-grams
    1. **Data Preprocessing:** Clean and tokenize the text data, splitting it into individual words or characters. 
    2. **N-gram Model Training:** Train the N-gram model on the preprocessed text data, estimating the conditional probabilities of observing the next item given its context. 
    3. **Prediction:** Given a sequence of words or characters, use the trained N-gram model to predict the most likely next word or character based on the preceding context. 
    4. **Evaluation:** Evaluate the performance of the language model using metrics such as perplexity, which measures how well the model predicts the test data. 
    
    > **Conclusion:** Overall, N-gram models provide a simple yet effective approach to language modeling, although they have limitations in capturing long-range dependencies and handling data sparsity. Nonetheless, they are widely used in NLP due to their simplicity and efficiency. 
    """)

st.divider()

st.markdown('<a id="interactive-practical"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: N-Gram Text Generation")
st.markdown("""
Let's see the **Limited Context** limitation of an N-gram model in action! 

1. Enter a large body of training text.
2. The AI will learn the Bigram ($N=2$) probabilities.
3. It will generate a random sentence strictly by jumping from one word to the next most probable word.
""")

with st.container(border=True):
    default_text = "The quick brown fox jumps over the lazy dog. The dog barks at the fox. The fox runs away into the dark forest. The forest is scary and dark. The dog goes back to the house."
    user_corpus = st.text_area("Training Corpus:", value=default_text, height=100)
    
    col1, col2 = st.columns(2)
    with col1:
        start_word = st.text_input("Starting Word:", value="the").lower().strip()
    with col2:
        num_words = st.slider("Number of words to generate:", min_value=5, max_value=20, value=10)
    
    if st.button("Generate Sentence"):
        if not user_corpus or not start_word:
            st.warning("Please provide a corpus and a starting word.")
        else:
            tokens = word_tokenize(user_corpus.lower())
            
            if start_word not in tokens:
                st.error(f"The starting word '{start_word}' is not in the corpus!")
            else:
                bgs = list(bigrams(tokens))
                cfd = ConditionalFreqDist(bgs)
                
                generated_sentence = [start_word]
                current_word = start_word
                
                # Generate text based on probability distribution
                for i in range(num_words - 1):
                    predictions = cfd[current_word]
                    if not predictions:
                        # Dead end reached
                        break
                    
                    # Get words and their frequencies
                    words = list(predictions.keys())
                    weights = list(predictions.values())
                    
                    # Randomly pick the next word weighted by its probability
                    next_word = random.choices(words, weights=weights, k=1)[0]
                    generated_sentence.append(next_word)
                    current_word = next_word
                
                final_text = " ".join(generated_sentence)
                
                st.success("Text Generated!")
                st.subheader(final_text.capitalize() + ".")
                
                st.info("Notice how the sentence might sound grammatically correct for 2 words at a time, but the overall meaning of the sentence might be nonsense! This is the exact reason **Neural Language Models** were invented to track deep, long-range context.")
