import streamlit as st
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.tag import pos_tag

# Streamlit caching to avoid downloading NLTK data on every rerun
@st.cache_resource
def download_nltk_data():
    nltk.download('punkt', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('punkt_tab', quiet=True)

download_nltk_data()

st.set_page_config(page_title="Practicals", page_icon="💻", layout="wide")

st.title("Interactive NLP Practicals")
st.markdown("Test out basic NLP operations using **NLTK**.")

# Default text
default_text = "Natural Language Processing is fascinating. It allows computers to understand human language! The University of Mumbai syllabus covers many interesting topics."

user_text = st.text_area("Enter some text to analyze:", value=default_text, height=150)

if st.button("Analyze Text"):
    if user_text:
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("1. Tokenization")
            st.markdown("Breaking text into smaller units (tokens).")
            
            st.write("**Sentence Tokenization:**")
            sentences = sent_tokenize(user_text)
            st.write(sentences)
            
            st.write("**Word Tokenization:**")
            words = word_tokenize(user_text)
            st.write(words)
            
        with col2:
            st.subheader("2. Part-of-Speech (POS) Tagging")
            st.markdown("Assigning grammatical tags to words.")
            
            # Use the tokenized words from before
            pos_tags = pos_tag(words)
            
            # Format nicely for display
            st.dataframe(pos_tags, column_config={"0": "Word", "1": "POS Tag"}, use_container_width=True)
            
        st.divider()
        st.subheader("3. Word Frequency (Simple N-gram counting)")
        st.markdown("Counting the frequency of each unigram.")
        freq_dist = nltk.FreqDist(words)
        st.bar_chart(list(freq_dist.values()))

    else:
        st.warning("Please enter some text to analyze.")
