from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import spacy
from collections import Counter
import pandas as pd

@st.cache_resource
def load_spacy():
    try:
        return spacy.load("en_core_web_sm")
    except OSError:
        st.error("spaCy model 'en_core_web_sm' not found. Please install it.")
        return None

nlp = load_spacy()

st.title("Text Summarizer & Keyword Extractor")
st.markdown("This tool uses an **Extractive Summarization** approach. It tokenizes the document into sentences, calculates the frequency of important non-stop words using `spaCy`, and then scores each sentence. The sentences with the highest scores are extracted to form the summary!")

st.divider()

default_text = """
Natural language processing (NLP) is a subfield of linguistics, computer science, and artificial intelligence concerned with the interactions between computers and human language, in particular how to program computers to process and analyze large amounts of natural language data. The goal is a computer capable of "understanding" the contents of documents, including the contextual nuances of the language within them. The technology can then accurately extract information and insights contained in the documents as well as categorize and organize the documents themselves.
Challenges in natural language processing frequently involve speech recognition, natural-language understanding, and natural-language generation.
Early NLP systems were based on complex sets of hand-written rules. Starting in the late 1980s, however, there was a revolution in natural language processing with the introduction of machine learning algorithms for language processing. This was due to both the steady increase in computational power and the gradual lessening of the dominance of Chomskyan theories of linguistics.
"""

user_text = st.text_area("Paste a long article or document here:", value=default_text.strip(), height=250)
summary_length = st.slider("Number of sentences in summary:", min_value=1, max_value=10, value=3)

if st.button("Summarize Text", type="primary"):
    if not nlp:
        st.stop()
        
    if len(user_text.strip()) < 50:
        st.warning("Please provide a longer text to summarize.")
        st.stop()
        
    doc = nlp(user_text)
    
    # 1. Calculate Word Frequencies (excluding stopwords and punctuation)
    keyword_freq = Counter()
    for token in doc:
        if not token.is_stop and not token.is_punct and token.text.strip():
            keyword_freq[token.lemma_.lower()] += 1
            
    # Normalize frequencies by max frequency
    max_freq = max(keyword_freq.values()) if keyword_freq else 1
    for word in keyword_freq.keys():
        keyword_freq[word] = keyword_freq[word] / max_freq
        
    # 2. Score Sentences
    sentence_scores = {}
    sentences = list(doc.sents)
    
    for sent in sentences:
        score = 0
        for token in sent:
            lemma = token.lemma_.lower()
            if lemma in keyword_freq:
                score += keyword_freq[lemma]
        # Normalize score by sentence length to prevent heavily favoring long sentences
        sentence_scores[sent] = score / (len(sent) + 1)
        
    # 3. Get Top Sentences
    import heapq
    top_sentences = heapq.nlargest(summary_length, sentence_scores, key=sentence_scores.get)
    
    # Sort them back into their original chronological order
    summary = [sent.text for sent in sentences if sent in top_sentences]
    
    st.write("---")
    st.header("📝 Extractive Summary")
    st.info(" ".join(summary))
    
    st.divider()
    
    st.header("🔑 Top Keywords Extracted")
    # Get top 10 keywords
    top_keywords = keyword_freq.most_common(10)
    kw_data = [{"Keyword": kw[0].capitalize(), "Relative Importance": f"{kw[1]*100:.1f}%"} for kw in top_keywords]
    st.dataframe(pd.DataFrame(kw_data), use_container_width=True, hide_index=True)
