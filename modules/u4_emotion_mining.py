from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Emotion Mining")

st.markdown("""
**Emotion Mining**, a specialized subfield within **Affective Computing**, aims to detect, analyze, and evaluate human feelings towards different events, issues, or services. 

While Sentiment Analysis generally looks at simple polarity (Positive/Negative/Neutral), Emotion Mining dives deeper into the complex spectrum of human psychology. It mines emotions from a variety of observational data, including written text, facial expressions, speech, and even physical movements!
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("How Emotion Mining Works")
    st.markdown("""
    1. **Data Collection:** Textual data is gathered from sources like Twitter, Facebook, customer feedback, and emails.
    2. **Preprocessing:** Text undergoes tokenization, stop-word removal, and stemming/lemmatization to clean the noise.
    3. **Emotion Detection:** Uses emotion lexicons or Deep Learning models (like RNNs or Transformers) trained on emotion-labeled data.
    4. **Feature Extraction:** Extracts specific emotional categories (e.g., Joy, Sadness, Anger) and measures *emotional intensity/valence*.
    5. **Analysis & Interpretation:** Identifying trends, patterns, and context (e.g., detecting if a user is sarcastically angry or genuinely frustrated).
    """)

with col2:
    st.header("Major Applications")
    st.markdown("""
    * 🛍️ **Customer Care:** Predicting sales or modifying service based on deep customer satisfaction and emotional reaction.
    * 🎓 **E-Learning (ITS):** Intelligent Tutoring Systems that adjust teaching materials based on a student's mental state and frustration level.
    * 🎵 **Human-Computer Interaction (HCI):** Computers monitoring a user's emotion to suggest suitable music or movies.
    * 🕵️ **Author Profiling:** Using detected emotions as input to other models to identify a writer's age or gender.
    * 🧠 **Psychology & Mental Health:** Inferring a patient's state of mind over time to detect depression, stress, or suicidal ideation early.
    """)

st.divider()

st.header("Models of Basic Emotions")
st.markdown("Throughout history, theorists have proposed different models for categorizing foundational human emotions. These models form the mathematical basis for how NLP algorithms classify textual emotion.")

c3, c4 = st.columns(2)
with c3:
    st.info("**Paul Ekman's 6 Basic Emotions (1970s)**\nThe most widely used model in Affective Computing. States that humans have 6 universal emotions recognized across all cultures: *Joy, Sadness, Anger, Fear, Disgust, and Surprise*.")
with c4:
    st.success("**Robert Plutchik's Wheel of Emotions (1980s)**\nA more complex model featuring 8 primary bipolar emotions: *Joy vs Sadness, Anger vs Fear, Trust vs Disgust, and Surprise vs Anticipation*, which can blend together.")

st.divider()

st.header("💻 Interactive Practical: Affective Computing Simulator")
st.markdown("Let's simulate a deep Emotion Mining model. Type a short social media post below, and our model will map it to one of Ekman's 6 Basic Emotions!")

with st.container(border=True):
    user_post = st.text_area(
        "Type a social media post (or use the default):", 
        value="I can't believe I missed my flight because the train broke down. This is the absolute worst day ever.",
        height=100
    )
    
    if st.button("Extract Deep Emotion", type="primary"):
        st.write("---")
        with st.spinner("Processing through Recurrent Neural Network..."):
            time.sleep(1.2)
            
        post_lower = user_post.lower()
        
        # Simple mock logic to determine emotion based on keywords
        if any(word in post_lower for word in ["worst", "hate", "mad", "angry", "furious", "broke down", "missed"]):
            emotion = "Anger 😡"
            intensity = "High (85%)"
        elif any(word in post_lower for word in ["sad", "cry", "depressed", "heartbroken", "loss", "grief"]):
            emotion = "Sadness 😢"
            intensity = "High (90%)"
        elif any(word in post_lower for word in ["wow", "can't believe", "shocked", "sudden", "unexpected"]):
            emotion = "Surprise 😲"
            intensity = "Medium (70%)"
        elif any(word in post_lower for word in ["scared", "terrified", "fear", "anxious", "panic"]):
            emotion = "Fear 😨"
            intensity = "High (88%)"
        elif any(word in post_lower for word in ["gross", "ew", "disgusting", "nasty", "sick"]):
            emotion = "Disgust 🤢"
            intensity = "Medium (65%)"
        else:
            emotion = "Joy / Neutral 😊"
            intensity = "Varies"
            
        col5, col6 = st.columns(2)
        
        with col5:
            st.metric(label="Primary Ekman Emotion", value=emotion)
        with col6:
            st.metric(label="Emotional Intensity", value=intensity)
            
        st.caption("By tying textual data to psychological models, NLP allows machines to 'understand' our state of mind!")
