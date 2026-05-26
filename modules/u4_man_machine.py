from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Man-Machine Interfaces")

st.markdown("""
Ever since computers entered our lives, they have dictated *how* we interact with them. Humans communicate using messy, fluid speech, but computers historically required precise programming logic. 

**Natural Language Processing (NLP)** aims to completely flip this dynamic, allowing computers to adapt to human communication. 
This man-machine interaction pipeline consists of three core branches: **Input**, **Processing**, and **Output**.
""")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.header("1. Input Recognition")
    st.markdown("""
    The system must first "read" or "hear" the human data.
    
    * 📄 **Optical Character Recognition (OCR):** Translates images of typed or handwritten text into machine-readable characters. Highly successful (e.g., Project Gutenberg digitizing 57,000+ books).
    * ✍️ **Handwriting Recognition:** Harder than OCR due to extreme human variance. Often requires training neural networks on a specific user's writing style.
    * 🎙️ **Speech Recognition:** The hardest input challenge. Must deal with accents, pitch, background noise, and cultural pronunciations.
    """)

with col2:
    st.header("2. Processing (NLU)")
    st.markdown("""
    **Natural Language Understanding (NLU)** is considered an "AI-hard" problem. It takes the messy unstructured input and makes it structured.
    
    * **Core Tasks:** Tokenization, Part-of-Speech tagging, Named Entity Recognition, and finding keywords (TF-IDF).
    * **Advanced Tasks:** Detecting deep human emotions and sentiment.
    * **Linguistic Challenges:** What is trivial in English (like splitting words by spaces) is incredibly difficult in non-phonetic languages like Chinese or Japanese where spaces aren't used!
    """)

with col3:
    st.header("3. Output Generation (NLG)")
    st.markdown("""
    **Natural Language Generation (NLG)** is the task of turning machine knowledge back into fluid human language.
    
    * **Document Planning:** The system decides the overall structure, syntax, and voice (first person, formal, etc.).
    * **Speech Synthesis:** Requires converting text to audio with correct pronunciation, pitch, and intonation (prosody).
    * **Automated Content:** Used by companies (like *The Washington Post*) to auto-generate financial reports and news articles from raw data spreadsheets!
    """)

st.divider()

st.header("💻 Interactive Practical: The 3-Step Pipeline")
st.markdown("Let's simulate the full Man-Machine Interface pipeline. Imagine a user speaking a messy command to their smart home assistant.")

with st.container(border=True):
    st.write("### 🗣️ User Input (Raw Audio Waveform)")
    st.audio("https://www.soundjay.com/buttons/sounds/button-09.mp3") # Placeholder tiny beep for UI effect
    st.caption("*User actually said: 'Uhh, hey machine, turn off the living room lights... actually wait, dim them to like 20 percent.'*")
    
    if st.button("Run Full NLP Pipeline", type="primary"):
        st.write("---")
        
        c4, c5, c6 = st.columns(3)
        
        with c4:
            with st.spinner("Recognizing..."):
                time.sleep(1)
            st.success("**1. Input Recognition**")
            st.code("Speech-to-Text (ASR)", language="text")
            st.write("*Transcription:* 'uhh hey machine turn off the living room lights actually wait dim them to like twenty percent'")
            
        with c5:
            with st.spinner("Processing..."):
                time.sleep(1.5)
            st.success("**2. Processing (NLU)**")
            st.code("""
{
  "intent": "SET_LIGHT_LEVEL",
  "target": "living_room",
  "value": 20,
  "confidence": 0.98
}
            """, language="json")
            st.write("*The NLU Engine stripped the stop-words, ignored the self-correction, and extracted the exact structured JSON intent.*")
            
        with c6:
            with st.spinner("Generating..."):
                time.sleep(1)
            st.success("**3. Output Generation (NLG)**")
            st.code("Text-to-Speech (TTS)", language="text")
            st.write("*Generated Response:* 'Okay, I have dimmed the living room lights to 20 percent.'")
            st.caption("*(Sent to Voice Synthesizer)*")
