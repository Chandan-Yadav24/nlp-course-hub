from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Unit 3 Summary")

st.markdown("""
### Core Concepts
* **Semantics in NLP:** Semantics deals with the meaning of words and sentences, which is crucial for understanding language in NLP applications.
* **Vector Semantics:** Words are represented as vectors in multi-dimensional space, allowing machines to process language mathematically.
* **Word Representation:** Words can be encoded using one-hot encoding (sparse) or dense vectors (word embeddings).
* **Measuring Similarity:** Techniques like *cosine similarity* and *Euclidean distance* help measure how similar two words or documents are.

### Advanced Models & Techniques
* **Word Embeddings:** Methods like Word2Vec, GloVe, and FastText generate meaningful word representations based on their context.
* **Latent Semantic Analysis (LSA):** Uses Singular Value Decomposition (SVD) to reduce dimensions and uncover hidden relationships between words.
* **Predictive Models for Embeddings:** Techniques like Skip-Gram and CBOW predict word meanings based on surrounding context.

### Meaning & Context
* **Word Sense Disambiguation (WSD):** Determines the correct meaning of a word in context using knowledge-based or machine learning techniques.
* **WordNet:** A lexical database that groups words into synsets and provides semantic relationships like hypernyms and hyponyms.

### Real World Impact
* **Applications in NLP:** These concepts are widely used in chatbots, search engines, machine translation, sentiment analysis, and information retrieval.
""")

st.divider()

st.header("🧠 Unit 3 Review Flashcards")
st.markdown("Test your knowledge before moving on to Unit 4!")

# Simple flashcard state management
if "u3_flashcard_idx" not in st.session_state:
    st.session_state.u3_flashcard_idx = 0
if "u3_show_answer" not in st.session_state:
    st.session_state.u3_show_answer = False

flashcards = [
    {"q": "What is the difference between One-Hot Encoding and Dense Embeddings?", "a": "One-Hot creates massive sparse vectors with no semantic meaning. Dense embeddings create compact vectors of continuous floats that naturally cluster similar meanings together."},
    {"q": "Which distance metric is preferred in NLP and why?", "a": "Cosine Similarity, because it measures the angle between vectors, completely ignoring their magnitude (frequency)."},
    {"q": "What is the difference between CBOW and Skip-gram?", "a": "CBOW predicts a single target word based on surrounding context words. Skip-gram predicts the surrounding context words based on a single target word."},
    {"q": "What is a 'Synset' in WordNet?", "a": "A group of words (synonyms) that all express the exact same cognitive concept."},
    {"q": "What is Word Sense Disambiguation (WSD)?", "a": "The algorithmic process of determining the exact meaning of an ambiguous word (like 'bank' or 'apple') based on its surrounding context sentence."}
]

# Flashcard UI
with st.container(border=True):
    current_card = flashcards[st.session_state.u3_flashcard_idx]
    
    st.subheader(f"Card {st.session_state.u3_flashcard_idx + 1} of {len(flashcards)}")
    
    st.info(f"**Question:** {current_card['q']}")
    
    if st.session_state.u3_show_answer:
        st.success(f"**Answer:** {current_card['a']}")
        
    st.write("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("⬅️ Previous", disabled=(st.session_state.u3_flashcard_idx == 0)):
            st.session_state.u3_flashcard_idx -= 1
            st.session_state.u3_show_answer = False
            st.rerun()
            
    with col2:
        if st.button("🔄 Flip Card", use_container_width=True):
            st.session_state.u3_show_answer = not st.session_state.u3_show_answer
            st.rerun()
            
    with col3:
        if st.button("Next ➡️", disabled=(st.session_state.u3_flashcard_idx == len(flashcards) - 1)):
            st.session_state.u3_flashcard_idx += 1
            st.session_state.u3_show_answer = False
            st.rerun()
