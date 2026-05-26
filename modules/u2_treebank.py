from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os

st.title("Treebank")

st.markdown("""
A **Treebank** is a corpus of text data annotated with syntactic structure, typically in the form of parse trees or dependency structures. It serves as a valuable resource for training and evaluating natural language processing (NLP) systems, particularly parsers, which analyze the grammatical structure of sentences.
""")

image1_path = "assets/treebank_concept.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Concept of a Treebank: Text Annotated with Syntactic Structures")

st.divider()

st.header("Key Components and Characteristics")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **1. Annotated Data**
    A Treebank consists of text data (sentences, paragraphs) that have been manually annotated with syntactic information by linguists. This annotation includes the hierarchical structure representing phrases, clauses, and their relationships.
    
    **2. Parse Trees or Dependency Structures**
    The syntactic structure is usually represented using:
    * **Parse Trees:** Hierarchical structures showing how words are grouped into phrases and nested.
    * **Dependency Structures:** Represent relationships between words via directed links indicating syntactic dependencies.
    
    **3. Linguistic Annotation**
    Treebanks often include additional annotations like part-of-speech tags, morphological information, syntactic categories, and semantic roles to provide deep context.
    """)

with col2:
    st.markdown("""
    **4. Size and Coverage**
    They vary in size from small, domain-specific corpora to massive, general-purpose collections. Larger Treebanks with diverse text are critical for training robust NLP models.
    
    **5. Language and Domain**
    Treebanks exist for various languages and genres. Some focus on specific linguistic phenomena, while others (like *Universal Dependencies*) aim for broad coverage across multiple languages.
    
    **6. Development and Evaluation**
    They are the gold standard for developing and evaluating parsers. They provide labeled training data for machine learning models and act as standardized benchmarks for scoring parsing algorithms.
    """)

st.divider()

st.info("""
**Famous Treebanks:**
* **Penn Treebank** (English)
* **Universal Dependencies Treebanks** (Multiple Languages)
* **Prague Dependency Treebank** (Czech)
* **Chinese Treebank** (Chinese)

Overall, Treebanks play a crucial role in advancing research and development in NLP by providing annotated data for training, evaluation, and analysis of syntactic and semantic processing tasks.
""")

st.divider()

st.header("💻 Interactive Practical: Treebank Bracket Notation")
st.markdown("In a digital Treebank, a parse tree is often stored as a string using nested brackets. Type a simple sentence below to see a simulated 'Penn Treebank style' bracketed representation!")

with st.container(border=True):
    user_sentence = st.text_input("Enter a simple sentence (e.g. 'The cat sat'):", value="The quick brown fox jumps.")
    
    if st.button("Generate Mock Treebank Notation"):
        if user_sentence:
            words = user_sentence.strip().split()
            
            # Very crude mock parser just to show bracket notation format
            # In a real scenario, this would use a complex PCFG or neural parser
            mock_tree = "(S "
            
            # Assume first half is NP, second half is VP for visualization
            mid = max(1, len(words) // 2)
            
            # Build NP
            mock_tree += "(NP "
            for w in words[:mid]:
                if w.lower() in ["the", "a", "an"]:
                    mock_tree += f"(DT {w}) "
                elif w.endswith("s"):
                    mock_tree += f"(NNS {w}) "
                else:
                    mock_tree += f"(NN {w}) "
            mock_tree = mock_tree.strip() + ") "
            
            # Build VP
            if mid < len(words):
                mock_tree += "(VP "
                for i, w in enumerate(words[mid:]):
                    if i == 0: # Assume first word of VP is the verb
                        mock_tree += f"(VBZ {w}) "
                    else:
                        mock_tree += f"(NN {w}) "
                mock_tree = mock_tree.strip() + ")"
                
            mock_tree += ")"
            
            st.write("---")
            st.write("### Raw Treebank String:")
            st.code(mock_tree, language="lisp")
            
            st.write("### What does this mean?")
            st.markdown("""
            * **S:** Sentence
            * **NP:** Noun Phrase
            * **VP:** Verb Phrase
            * **DT / NN / VBZ:** The specific Part-of-Speech tags
            
            Linguists spend thousands of hours manually writing these nested brackets to create the "Gold Standard" Treebanks used to train modern AI models!
            """)
        else:
            st.warning("Please enter a sentence.")
