from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import spacy

st.title("Phases of Natural Language Processing")

# Index for easy navigation
st.markdown("""
### 📑 Index (Navigate to Phase)
* [1. Tokenization](#tokenization)
* [2. Text Cleaning and Preprocessing](#text-cleaning-and-preprocessing)
* [3. Part-of-Speech (POS) Tagging](#part-of-speech-pos-tagging)
* [4. Named Entity Recognition (NER)](#named-entity-recognition-ner)
* [5. Dependency Parsing (Syntax Analysis)](#dependency-parsing-syntax-analysis)
* [6. Semantic Analysis](#semantic-analysis)
* [7. Sentiment Analysis](#sentiment-analysis)
* [8. Text Generation](#text-generation)
* [💻 **Interactive Practical Pipeline**](#interactive-practical-nlp-pipeline)
""")

st.divider()

image_path = "assets/nlp_phases_workflow.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="The NLP Pipeline")

st.markdown("""
Natural Language Processing (NLP) typically involves a sequence of interconnected phases to break down, process, and understand human language. While the exact steps can vary depending on the specific application, the common phases of NLP include:

<a id="tokenization"></a>
### Tokenization
This is the first step, which involves breaking down the raw text into smaller, manageable units called tokens. These tokens can be individual words, subwords, or characters, which helps in the further analysis of the text.

<a id="text-cleaning-and-preprocessing"></a>
### Text Cleaning and Preprocessing
In this phase, the text is cleaned by removing unnecessary elements like punctuation and special symbols. It also involves standardizing the text by converting it to lowercase, removing "stopwords" (common words like "the" and "is" that carry little meaning), and reducing words to their base or root forms through techniques like stemming or lemmatization.

<a id="part-of-speech-pos-tagging"></a>
### Part-of-Speech (POS) Tagging
Each token is assigned a grammatical category, such as a noun, verb, or adjective. This step is crucial for understanding the syntactic structure and grammar of the sentences.

<a id="named-entity-recognition-ner"></a>
### Named Entity Recognition (NER)
This phase focuses on identifying and categorizing specific real-world entities mentioned in the text. Examples include the names of people, organizations, locations, and dates, which is essential for extracting specific information from a document.

<a id="dependency-parsing-syntax-analysis"></a>
### Dependency Parsing (Syntax Analysis)
This step analyzes the syntactic structure of sentences by identifying how words relate to and modify one another. It represents these relationships as directed links (dependencies), which helps the machine understand the grammatical arrangement of the sentence.

<a id="semantic-analysis"></a>
### Semantic Analysis
Moving beyond grammar, this phase focuses on understanding the actual meaning of the text. It includes tasks like word sense disambiguation (determining the correct meaning of a word that has multiple meanings based on context), semantic role labeling, and calculating the semantic similarity between words or sentences.

<a id="sentiment-analysis"></a>
### Sentiment Analysis
This involves analyzing the text to determine the emotional tone or subjective opinion it expresses, categorizing it as positive, negative, or neutral. This is often achieved using machine learning classifiers or deep learning models.

<a id="text-generation"></a>
### Text Generation
In some NLP applications, the final phase involves generating new text based on the analyzed input or prompts. Techniques like sequence-to-sequence models and language modeling are used for tasks like language translation, creative writing, and dialogue systems.

*These phases are often highly interconnected, where the output of one step (like POS tagging) serves as the necessary input for a more complex downstream step (like dependency parsing or semantic analysis).*
""", unsafe_allow_html=True)

st.divider()

st.markdown('<a id="interactive-practical-nlp-pipeline"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: NLP Pipeline")
st.markdown("Let's pass a sentence through several of these phases simultaneously using **spaCy**!")

@st.cache_resource
def load_spacy_model():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        import subprocess
        subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
        return spacy.load("en_core_web_sm")

nlp = load_spacy_model()

sample_text = "Apple is looking at buying U.K. startup for $1 billion."
user_text = st.text_input("Enter text to run through the pipeline:", value=sample_text)

if st.button("Run Pipeline"):
    if user_text:
        doc = nlp(user_text)
        
        tab1, tab2, tab3 = st.tabs(["Tokenization & Cleaning", "POS Tagging", "Named Entity Recognition (NER)"])
        
        with tab1:
            st.markdown("**Tokens extracted (with punctuation and stopwords identified):**")
            tokens_data = [{"Token": t.text, "Is Stopword?": t.is_stop, "Is Punctuation?": t.is_punct} for t in doc]
            st.dataframe(tokens_data, use_container_width=True)
            
        with tab2:
            st.markdown("**Part-of-Speech assigned to each token:**")
            pos_data = [{"Token": t.text, "Base Form (Lemma)": t.lemma_, "POS": t.pos_, "Detailed Tag": t.tag_} for t in doc]
            st.dataframe(pos_data, use_container_width=True)
            
        with tab3:
            st.markdown("**Entities identified in your text:**")
            if len(doc.ents) > 0:
                ent_data = [{"Entity": ent.text, "Label": ent.label_, "Explanation": spacy.explain(ent.label_)} for ent in doc.ents]
                st.dataframe(ent_data, use_container_width=True)
            else:
                st.info("No named entities found in the text.")
