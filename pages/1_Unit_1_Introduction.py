import streamlit as st

st.set_page_config(page_title="Unit 1: Introduction to NLP", page_icon="📝")

st.title("Unit 1: Introduction to NLP and Language Modelling")

st.header("1. Introduction to NLP")
st.markdown("""
**Natural Language Processing (NLP)** is a subfield of linguistics, computer science, and artificial intelligence concerned with the interactions between computers and human language, in particular how to program computers to process and analyze large amounts of natural language data.

### Applications of NLP
* Machine Translation (e.g., Google Translate)
* Speech Recognition (e.g., Siri, Alexa)
* Sentiment Analysis
* Chatbots and Virtual Assistants
* Text Summarization
* Information Extraction

### NLP Phases
Typically, NLP involves several phases:
1. **Lexical/Morphological Analysis**: Identifying and analyzing the structure of words.
2. **Syntactic Analysis (Parsing)**: Analyzing the words in a sentence for grammar and arranging them in a manner that shows the relationship among the words.
3. **Semantic Analysis**: Drawing the exact meaning or the dictionary meaning from the text.
4. **Discourse Integration**: The meaning of any sentence depends upon the meaning of the sentence just before it.
5. **Pragmatic Analysis**: Deriving those aspects of language which require real-world knowledge.

### Difficulty of NLP
* **Ambiguity**: Words can have multiple meanings depending on the context.
    * *Lexical ambiguity*: 'Bank' (financial institution vs. river bank).
    * *Syntactic ambiguity*: "I saw the man with the telescope".
* **Spelling errors and Noisy Channel Model**: Dealing with typos and informal text. The Noisy Channel Model is a framework used in spell checkers and machine translation.

### Parts-of-speech and Formal Grammar
* **Parts-of-Speech (POS)**: Noun, Verb, Adjective, Adverb, Pronoun, Preposition, Conjunction, Interjection.
* **Formal Grammar**: A set of rules for generating the sentences of a language.
""")

st.divider()

st.header("2. Language Modelling")
st.markdown("""
Language modeling is the task of predicting the next word or character in a document.

### N-gram Models
An N-gram is a contiguous sequence of *n* items from a given sample of text or speech.
* **Unigram**: "Hello"
* **Bigram**: "Hello world"
* **Trigram**: "Hello world today"

**Smoothing techniques**: Used to handle zero probability issues in N-gram models (e.g., Laplace smoothing).

### Evaluating Language Models
* **Perplexity**: A measurement of how well a probability model predicts a sample. A lower perplexity indicates a better model.

### Neural Language Models
Neural networks are used to overcome the data sparsity problem of N-gram models by representing words in a distributed space (embeddings).
* **Basics**: Feed-forward neural networks, Recurrent Neural Networks (RNNs).
* **Training**: Using backpropagation and optimization algorithms like SGD or Adam.
""")

st.divider()

st.header("3. Python Libraries for NLP")
st.markdown("""
Here are the most popular Python libraries for NLP:

1. **NLTK (Natural Language Toolkit)**: A leading platform for building Python programs to work with human language data. Provides easy-to-use interfaces to over 50 corpora and lexical resources such as WordNet.
2. **spaCy**: Industrial-strength NLP in Python. Designed specifically for production use and helps you build applications that process and "understand" large volumes of text. Fast and accurate.
3. **gensim**: Robust open-source vector space modeling and topic modeling toolkit. Good for Word2Vec, FastText, and Document Embeddings.
""")

st.info("Check out the **Practicals** page to see some of these libraries in action!")
