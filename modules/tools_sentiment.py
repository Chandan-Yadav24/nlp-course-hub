from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Download VADER lexicon quietly
@st.cache_resource
def load_vader():
    try:
        nltk.download('vader_lexicon', quiet=True)
        return SentimentIntensityAnalyzer()
    except Exception as e:
        st.error(f"Failed to load VADER sentiment analyzer: {e}")
        return None

sia = load_vader()

st.title("Sentiment & Emotion Analyzer")
st.markdown("Use this real NLP tool to analyze the polarity and sentiment of any text. Powered by NLTK's **VADER** (Valence Aware Dictionary and sEntiment Reasoner), which is specifically attuned to sentiments expressed in social media, including punctuation and emojis!")

st.divider()

user_text = st.text_area(
    "Enter text to analyze its sentiment:",
    value="I absolutely LOVE this new update! It's so incredibly fast and useful. 😍 However, the battery drain is quite frustrating...",
    height=150
)

if st.button("Analyze Sentiment", type="primary"):
    if not sia:
        st.stop()
        
    scores = sia.polarity_scores(user_text)
    
    st.write("---")
    st.header("Overall Sentiment Results")
    
    compound = scores['compound']
    
    # Determine overall status
    if compound >= 0.05:
        status = "Positive 😊"
        color = "green"
    elif compound <= -0.05:
        status = "Negative 😠"
        color = "red"
    else:
        status = "Neutral 😐"
        color = "gray"
        
    st.markdown(f"<h2 style='text-align: center; color: {color};'>{status} (Score: {compound:.2f})</h2>", unsafe_allow_html=True)
    st.caption("*The Compound score is a normalized, weighted composite score calculated between -1 (most extreme negative) and +1 (most extreme positive).*")
    
    st.divider()
    
    st.header("Detailed Breakdown")
    st.markdown("VADER breaks down the text into the proportion of text that falls in each category:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Positive Proportion", value=f"{scores['pos']*100:.1f}%")
    with col2:
        st.metric(label="Neutral Proportion", value=f"{scores['neu']*100:.1f}%")
    with col3:
        st.metric(label="Negative Proportion", value=f"{scores['neg']*100:.1f}%")
        
    st.write("---")
    st.markdown("### How VADER works under the hood:")
    st.markdown("""
    * **Capitalization matters:** "I am SAD" is scored more negatively than "I am sad".
    * **Punctuation matters:** "I love this!!!" is scored more positively than "I love this".
    * **Conjunctions shift polarity:** In the text "The food is great, BUT the service is terrible", VADER heavily weights the sentiment *after* the "but".
    * **Emojis:** VADER actually understands UTF-8 encoded emojis! 😍 adds positive weight.
    """)
