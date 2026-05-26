from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Unit 2 Summary: Morphology & Parsing")

st.markdown("""
These concepts form the foundation of many NLP tasks and techniques, providing methods for analyzing and understanding the structure of text data. Here is a recap of the key concepts covered in this unit:
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    #### 🔤 Morphology & Part-of-Speech (POS)
    * **Computational Morphology:** Analyzing the internal structure of words (tokenization, stemming, lemmatization, morphological/compound analysis).
    * **Lemmatization:** Reduces words to their base canonical form (lemma). More accurate than stemming as it considers context.
    * **POS Tagging:** Assigns grammatical categories (noun, verb, etc.) to words. Crucial for parsing and sentiment analysis.
    * **Tagset:** Predefined set of standard POS tags used in NLP tasks.
    
    #### 🧠 POS Tagging Approaches
    * **Early Approaches:** Rule-based (handcrafted rules) and TBL (Transformation-Based Learning from annotated data).
    * **HMM:** Applies Hidden Markov Models using transition and emission probabilities to assign tags.
    * **Neural Models:** Employs deep neural networks (like RNNs/LSTMs) to learn complex mappings between words and tags.
    """)

with col2:
    st.markdown("""
    #### 🌳 Syntactic Parsing
    * **Top-down parsing:** Starts from the root of the parse tree and works downwards towards the leaves.
    * **Bottom-up parsing:** Starts from the leaves (words) and works upwards to the root.
    * **Treebank:** Annotated corpus of text data with syntactic structures (parse trees or dependency structures) used as gold standard training data.
    
    #### 📈 Statistical Parsing
    * **Statistical Parsing:** Utilizes statistical models and machine learning for syntactic parsing rather than strict handcrafted rules.
    * **PCFG:** Probabilistic Context-Free Grammar extends standard CFGs with probabilities to model the likelihood of grammar rules and handle ambiguity.
    * **Probabilistic CKY:** Extends the CKY dynamic programming algorithm to calculate and find the most probable parse tree using a PCFG.
    """)

st.divider()

st.header("💻 Interactive Practical: Unit 2 Flashcards")
st.markdown("Test your knowledge of Unit 2! Click the flashcards below to reveal the definitions.")

# Setup flashcards data
flashcards = {
    "Lemmatization": "Reduces words to their base or canonical form (lemma) considering context. More accurate than stemming.",
    "Tagset": "A predefined, standardized set of part-of-speech tags (like NN, VB) used in NLP tasks.",
    "HMM (Hidden Markov Model)": "A statistical approach for POS tagging that utilizes transition (tag-to-tag) and emission (tag-to-word) probabilities.",
    "Treebank": "An annotated corpus of text data with manually labeled syntactic structures, used for training and evaluation.",
    "Top-Down Parsing": "A parsing strategy that starts from the root of the parse tree and works downwards.",
    "PCFG": "An extension of CFG that assigns probabilities to grammar rules, helping parsers resolve structural ambiguity."
}

# Initialize session state for flashcards if not exists
for term in flashcards.keys():
    if f"flip_{term}" not in st.session_state:
        st.session_state[f"flip_{term}"] = False

def flip_card(t):
    st.session_state[f"flip_{t}"] = not st.session_state[f"flip_{t}"]

# Display flashcards in a grid
cols = st.columns(3)
for i, (term, definition) in enumerate(flashcards.items()):
    col = cols[i % 3]
    with col:
        with st.container(border=True):
            if not st.session_state[f"flip_{term}"]:
                st.markdown(f"<h4 style='text-align: center; padding: 20px 0;'>{term}</h4>", unsafe_allow_html=True)
                st.button("Reveal Definition", key=f"btn_{term}", on_click=flip_card, args=(term,), use_container_width=True)
            else:
                st.markdown(f"<p style='text-align: center; padding: 10px 0; font-style: italic;'>{definition}</p>", unsafe_allow_html=True)
                st.button("Hide Definition", key=f"btn_{term}", on_click=flip_card, args=(term,), use_container_width=True)
