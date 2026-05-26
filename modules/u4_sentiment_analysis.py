from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Sentiment Analysis")

st.markdown("""
**Sentiment Analysis**, also known as **Opinion Mining**, is the field of NLP dedicated to extracting the positive, negative, or neutral orientation that a writer expresses toward a specific object or product. 

By digging deep into text, algorithms can study the mindset of an audience. Depending on the purpose, Sentiment Analysis can be scoped to:
* **Document-level:** Evaluates the entire text as a whole.
* **Sentence-level:** Evaluates the sentiment of individual sentences.
* **Sub-sentence level:** Evaluates specific sub-expressions within a sentence.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("Types of Sentiment Analysis")
    st.markdown("""
    1. 📊 **Graded Sentiment Analysis:** Detects fine-grained polarity. For example, interpreting a 5-star review as *Very Positive* and a 1-star review as *Very Negative*.
    2. 🎭 **Emotion Detection:** Goes beyond simple polarity to detect specific complex human emotions like happiness, frustration, anger, and sadness.
    3. 🔍 **Aspect-Based Sentiment Analysis:** Isolates specific features mentioned in text. (e.g., in "The phone battery is great but the screen is too small", *battery* is positive, *screen* is negative).
    """)

with col2:
    st.header("Methodology")
    st.markdown("""
    * **Labelling/Tagging:** Assigns Part-of-Speech tags to find explicit features (like adjectives).
    * **Feature Extraction:** Extracts Unigrams (single words), N-grams (multiple words), or matches against an External Lexicon (predefined list of positive/negative words).
    * **Classification:** 
      * *Rule-Based Approach:* Stems and tokenizes text, then counts the number of positive vs negative words using a lexicon.
      * *Automatic ML Approach:* Uses supervised learning (Naïve Bayes, SVM) or deep learning (RNNs) to find the deep semantic gist of the message.
    """)

st.divider()

st.header("Applications of Sentiment Analysis")
st.markdown("The applications of opinion mining are endless across finance, retail, and tech. The top 10 most popular uses include:")

c3, c4 = st.columns(2)
with c3:
    st.markdown("""
    1. **Social Media Monitoring:** Tracking brand perception on Twitter/Facebook.
    2. **Customer Feedback Analysis:** Finding patterns in product reviews and surveys.
    3. **Brand Reputation Management:** Identifying potential PR crises early.
    4. **Market Research:** Analyzing competitor sentiment and market trends.
    5. **Customer Service Optimization:** Analyzing complaints in real-time for faster routing.
    """)
with c4:
    st.markdown("""
    6. **Product Development:** Prioritizing new features based on user feedback.
    7. **Campaign Effectiveness:** Measuring how well an advertisement was received.
    8. **Risk Management:** Monitoring financial news for emerging market risks.
    9. **Sales Forecasting:** Predicting customer demand based on sentiment trends.
    10. **Competitive Analysis:** Analyzing competitors' weaknesses and strengths.
    """)

st.divider()

st.header("💻 Interactive Practical: Aspect-Based Emotion Analyzer")
st.markdown("Let's simulate a complex Sentiment Analysis pipeline. Type in a product review that contains mixed feelings, and see how an NLP model extracts Graded Sentiment, Emotion, and Aspect-Based sentiment!")

with st.container(border=True):
    user_review = st.text_area(
        "Type a product or restaurant review:", 
        value="The food was absolutely amazing and delicious, but the waiter was very rude and the wait time was frustratingly long.",
        height=100
    )
    
    if st.button("Run Opinion Mining", type="primary"):
        st.write("---")
        with st.spinner("Extracting features and classifying sentiment..."):
            time.sleep(1.2)
            
        st.subheader("NLP Output Results")
        
        c5, c6, c7 = st.columns(3)
        
        with c5:
            st.metric(label="Graded Sentiment", value="Neutral (Mixed)", delta="-0.2 Polarity Score", delta_color="off")
            
        with c6:
            st.metric(label="Primary Emotions Detected", value="Joy, Frustration")
            
        with c7:
            st.markdown("**Feature Extraction (N-grams):**")
            st.code("['absolutely amazing', 'very rude', 'frustratingly long']")
            
        st.write("---")
        st.write("### 🔍 Aspect-Based Breakdown")
        
        if "food" in user_review.lower():
            st.success("✅ **Aspect:** `Food` $\\rightarrow$ **Sentiment:** Very Positive *(amazing, delicious)*")
        if "waiter" in user_review.lower() or "service" in user_review.lower():
            st.error("❌ **Aspect:** `Service/Staff` $\\rightarrow$ **Sentiment:** Negative *(rude)*")
        if "time" in user_review.lower() or "wait" in user_review.lower():
            st.error("❌ **Aspect:** `Wait Time` $\\rightarrow$ **Sentiment:** Very Negative *(frustratingly long)*")
            
        st.caption("Notice how a simple Document-level analysis would just call this review 'Neutral'. But by using **Aspect-Based Analysis**, a business knows exactly *what* to fix!")
