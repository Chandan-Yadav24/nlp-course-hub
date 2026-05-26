from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time
import random

st.title("Chatbots & Dialogue Systems")

st.markdown("""
The simplest kinds of dialogue systems are **chatbots**, systems designed to carry on extended, unstructured conversations to mimic informal human interaction. Modern examples include Facebook’s *Blender-Bot* or Microsoft’s *XiaoIce*.

Like practically everything else in NLP, chatbot architectures historically fall into two distinct classes: **Rule-Based** and **Corpus-Based**, with modern systems using **Hybrid** architectures.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Rule-Based Chatbots")
    st.markdown("""
    Early chatbots relied on handwritten regex rules and templates.
    
    * 🛋️ **ELIZA (1966):** The most famous early chatbot. It simulated a Rogerian psychologist by reflecting the patient's statements back at them. (e.g., User: *"I went on a boat"*, ELIZA: *"Tell me more about boats"*). This allowed the bot to pretend it didn't need real-world knowledge!
    * 😠 **PARRY (1971):** Simulated a patient with schizophrenia. Unlike ELIZA, PARRY had internal "mental state" variables for *fear* and *anger*. If the user triggered a delusion topic, PARRY's fear variable spiked, changing its output to hostile responses. PARRY was arguably the first system to pass a Turing test among psychiatrists!
    """)

with col2:
    st.header("2. Corpus-Based Chatbots")
    st.markdown("""
    Instead of hand-built rules, these systems mine massive datasets of human-human conversations using deep learning (Encoder-Decoder systems).
    
    * **Data Intensive:** Requires billions of words. Trained on spoken corpora (like telephone switchboards), movie dialogues, or crowdsourced data.
    * **Pretraining:** Because massive structured datasets are rare, models often pretrain on pseudo-conversations scraped from Twitter, Reddit, and social media.
    * **Knowledge Grounding:** Modern bots extract facts from Wikipedia so they can tell stories or reference actual real-world knowledge during a chat.
    """)

st.divider()

st.header("3. Hybrid Architectures")
st.markdown("""
State-of-the-art chatbots (like those competing in the Amazon *Alexa Prize*) use a hybrid of rules, deep neural networks, and semantic frames. For example, the **Chirpy Cardinal** system uses:
1. **Entity Linking & Intent Classification:** To detect when a user changes the topic.
2. **Dialogue Act Classification:** To detect if the user is asking a question or just agreeing.
3. **Response Generators:** A mix of neural language models for free-chat, and handwritten scripted templates for specific topics (like asking for a movie review).
""")

st.divider()

st.header("💻 Interactive Practical: The ELIZA Simulator")
st.markdown("Let's travel back to 1966! Talk to ELIZA, the Rogerian Psychologist bot. Type a statement about yourself, and see how ELIZA uses simple rule-based transformations to keep the conversation going without actually understanding you.")

with st.container(border=True):
    user_input = st.text_input("Tell ELIZA about your day or your feelings:", value="I feel very sad about my exam results.")
    
    if st.button("Speak to ELIZA", type="primary"):
        st.write("---")
        with st.spinner("ELIZA is typing..."):
            time.sleep(0.8)
            
        inp = user_input.lower()
        
        # ELIZA mock rule-based logic
        response = ""
        if "i feel" in inp or "i am feeling" in inp:
            emotion = inp.split("feel")[-1].strip().split()[0]
            response = f"Why do you think you feel {emotion}?"
        elif "mother" in inp or "father" in inp or "family" in inp:
            response = "Tell me more about your family. How do they make you feel?"
        elif "sad" in inp or "depressed" in inp or "angry" in inp:
            response = "I am sorry to hear you are experiencing those negative emotions. Can you elaborate?"
        elif "happy" in inp or "excited" in inp:
            response = "It is good that you are feeling positive. What caused this?"
        elif "i want" in inp or "i need" in inp:
            item = inp.split("want")[-1].strip() if "want" in inp else inp.split("need")[-1].strip()
            response = f"What would it mean to you if you got {item}?"
        elif "why" in inp:
            response = "Why do you think?"
        elif "you" in inp:
            response = "We were discussing you, not me."
        else:
            fallbacks = [
                "Please tell me more.",
                "Let's change focus a bit... tell me about your childhood.",
                "Can you elaborate on that?",
                "I see. How does that make you feel?",
                "Very interesting."
            ]
            response = random.choice(fallbacks)
            
        st.success(f"**ELIZA:** {response}")
        st.caption("*Notice how ELIZA flips your 'I' statements into 'Why do you...' questions. This is pure regex rule-matching, not deep semantic understanding!*")
