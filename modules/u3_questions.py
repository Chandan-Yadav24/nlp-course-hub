from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Questions for Practice")

st.markdown("""
Test your understanding of **Unit 3: Semantics & Word Embedding** by attempting the following questions. These are excellent for exam preparation and conceptual review!
""")

st.divider()

questions = [
    "1. Define semantics and explain its importance in NLP.",
    "2. What is vector semantics, and how does it differ from traditional word representation?",
    "3. Explain the difference between one-hot encoding and word embeddings.",
    "4. What is cosine similarity, and why is it commonly used in NLP?",
    "5. Compare and contrast Word2Vec, GloVe, and FastText for word embeddings.",
    "6. What is Latent Semantic Analysis (LSA), and how does it improve document representation?",
    "7. Explain the Skip-Gram model and its role in learning word embeddings.",
    "8. How does Word Sense Disambiguation (WSD) help in NLP tasks?",
    "9. What is WordNet, and how does it structure semantic relations between words?",
    "10. List three applications of word embeddings in real-world NLP tasks."
]

hints = [
    "Think about how computers need to understand *meaning* (not just syntax) to translate languages, answer questions, or detect sentiment.",
    "Traditional = treating words as isolated IDs. Vector = arrays of continuous numbers where math distance equals semantic meaning.",
    "One-hot = Huge sparse arrays of mostly zeros, all words are equally distant. Embeddings = Short dense arrays of floats, similar words cluster together.",
    "Cosine similarity measures the *angle* between vectors rather than physical distance. It ignores vector magnitude (frequency), making it ideal for text.",
    "Word2Vec uses local prediction windows. GloVe uses global co-occurrence matrices. FastText breaks words into sub-word characters to handle typos.",
    "LSA uses Singular Value Decomposition (SVD) to compress massive sparse matrices into smaller dense ones, revealing 'hidden' topics.",
    "Skip-gram uses a target word to predict surrounding context words. It handles rare words very well.",
    "It solves polysemy. By analyzing context, it tells a machine whether 'bank' means a riverbank or a financial institution.",
    "WordNet groups synonyms into 'Synsets' and connects them via a graph of relations like Hypernyms (is-a) and Meronyms (part-of).",
    "Think about clustering, semantic search, machine translation, sentiment analysis, or virtual assistants."
]

st.header("Self-Assessment")
st.markdown("Try answering the questions below. If you get stuck, expand the question to reveal a conceptual hint!")

for i, q in enumerate(questions):
    with st.expander(f"**{q}**"):
        st.info(f"**Hint / Key Concept:** {hints[i]}")

st.divider()

st.header("💻 Interactive Practical: Practice Exam Simulator")
st.markdown("Want to practice typing out your answers? Use the text box below for a mock exam experience.")

with st.container(border=True):
    selected_q = st.selectbox("Select a question to practice:", questions)
    user_answer = st.text_area("Type your answer here:")
    
    if st.button("Submit for self-review"):
        if len(user_answer) < 10:
            st.warning("Please type a slightly longer answer to practice properly!")
        else:
            st.success("Great job practicing! Compare your thoughts against the hint below:")
            idx = questions.index(selected_q)
            st.info(f"**Did you mention:** {hints[idx]}")
