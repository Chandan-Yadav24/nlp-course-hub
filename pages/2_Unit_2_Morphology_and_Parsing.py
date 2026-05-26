import streamlit as st

st.set_page_config(page_title="Unit 2: Morphology & Parsing", page_icon="🌳")

st.title("Unit 2: Morphology & Parsing in NLP")

st.header("1. Computational Morphology & POS Tagging")
st.markdown("""
**Morphology** is the study of the internal structure of words.
* **Morphemes**: The smallest meaning-bearing units of a language (e.g., *un-believe-able-ly*).
* **Stemming**: Reducing words to their root or base form (e.g., *running* -> *run*). Can be crude and rule-based (like Porter Stemmer).
* **Lemmatization**: Reducing a word to its dictionary form (lemma). Requires a dictionary and morphological analysis (e.g., *better* -> *good*).

### Parts-of-Speech (POS) Tagging
The process of assigning a part-of-speech to each word in a corpus.
* **Tagset**: A standard set of POS tags. The Penn Treebank tagset is one of the most widely used (e.g., NN for Noun, VBD for Verb Past Tense).
* **Early Approaches**:
    * **Rule-based**: Using hand-written rules to resolve ambiguity.
    * **TBL (Transformation-Based Learning)**: Also known as Brill tagging. Learns rules from a tagged corpus to correct initial mistakes.
* **POS Tagging using HMM**: Hidden Markov Models are a generative probabilistic model used for POS tagging. It uses transition probabilities (tag to tag) and emission probabilities (tag to word).
* **POS Tagging using Neural Models**: Modern approaches use RNNs, LSTMs, or Transformers to perform sequence labeling for POS tagging, generally achieving state-of-the-art results.
""")

st.divider()

st.header("2. Parsing")
st.markdown("""
**Parsing** is the process of determining the syntactic structure of a sentence according to a formal grammar.

### Basic Concepts
* **Top-down parsing**: Starts with the root symbol and expands down to the sentence words.
* **Bottom-up parsing**: Starts with the words and builds trees up to the root symbol.
* **Treebank**: A text corpus in which each sentence has been annotated with syntactic structure. The Penn Treebank is the most famous example.

### Syntactic Parsing: CKY Parsing
The **Cocke-Kasami-Younger (CKY)** algorithm is a bottom-up parsing algorithm based on dynamic programming. It requires the grammar to be in Chomsky Normal Form (CNF).

### Statistical Parsing Basics
Natural languages are highly ambiguous. Statistical parsing uses probabilities to choose the most likely parse tree among many possible trees.

* **Probabilistic Context-Free Grammar (PCFG)**: A CFG where each rule has an associated probability. The probability of a parse tree is the product of the probabilities of the rules used to generate it.
* **Probabilistic CKY Parsing**: An extension of the CKY algorithm to find the most probable parse tree using a PCFG, often implemented using the Viterbi algorithm.
""")
