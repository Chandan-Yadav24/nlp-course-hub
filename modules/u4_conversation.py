from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("Human Conversation Properties")

st.markdown("""
Language is the mark of humanity, and **conversation (dialogue)** is its most fundamental arena. Before we can design conversational agents to converse with humans, we must understand the intricate, complex rules of how humans converse with each other.
""")

st.divider()

st.header("The Mechanics of Conversation")

col1, col2 = st.columns(2)

with col1:
    st.subheader("1. Turns & End-Pointing")
    st.markdown("""
    Conversation is a sequence of turns (like a game: I take a turn, then you). 
    * **Implication for AI:** A system must know when to *stop* talking if interrupted, and must perform **End-pointing** (detecting when a user is completely done speaking despite mid-sentence pauses) so it can respond.
    """)
    
    st.subheader("3. Grounding & Subdialogues")
    st.markdown("""
    * **Grounding:** Acknowledging understanding (like an `ACK` in data comms) so both parties share a *common ground*.
    * **Adjacency Pairs:** Questions expect Answers. Compliments expect Downplayers.
    * **Subdialogues:** Breaking away from the main topic for a *clarification question* (e.g., "Wait, did you say 4 PM or 5 PM?") before returning.
    """)

with col2:
    st.subheader("2. Speech Acts")
    st.markdown("""
    Each utterance is an *action*.
    * **Constatives:** Committing to a truth (answering, claiming, denying).
    * **Directives:** Trying to get the hearer to do something (asking, ordering).
    * **Commissives:** Committing to future action (promising, planning).
    * **Acknowledgments:** Expressing attitude (apologizing, greeting).
    """)
    
    st.subheader("4. Initiative & Implicature")
    st.markdown("""
    * **Mixed Initiative:** Normal human conversation shifts back and forth (I ask, you answer and ask back). Hard for AI to replicate (often stuck in rigid *System-initiative* loops).
    * **Implicature (Grice's Maxims):** Humans infer meaning based on relevance. If an agent asks "When do you want to travel?" and the user says "I have a meeting on the 12th", the AI must *infer* they need to travel on the 11th!
    """)

st.divider()

st.header("💻 Interactive Practical: Speech Act Classifier")
st.markdown("Let's test an NLP model's ability to classify human utterances into one of the four major Speech Acts. Type a sentence you might say to a digital assistant or a human.")

with st.container(border=True):
    user_utterance = st.selectbox(
        "Select or type an utterance:",
        [
            "Please turn off the living room lights.",
            "I promise I will pay you back tomorrow.",
            "The sky is blue today.",
            "Thank you so much for your help!",
            "I swear I didn't eat the last cookie."
        ]
    )
    
    if st.button("Classify Speech Act", type="primary"):
        st.write("---")
        with st.spinner("Analyzing linguistic intent..."):
            time.sleep(0.8)
            
        lower_u = user_utterance.lower()
        
        if "please" in lower_u or "turn" in lower_u or "could you" in lower_u:
            act = "Directive ➡️"
            desc = "Attempting to get the addressee to do something (requesting, ordering)."
        elif "promise" in lower_u or "will pay" in lower_u or "swear" in lower_u:
            act = "Commissive 🤝"
            desc = "Committing the speaker to some future course of action (promising, vowing)."
        elif "thank" in lower_u or "sorry" in lower_u or "hello" in lower_u:
            act = "Acknowledgment 🙏"
            desc = "Expressing attitude regarding a social action (thanking, apologizing, greeting)."
        else:
            act = "Constative 📢"
            desc = "Committing the speaker to something being the case (claiming, stating, denying)."
            
        st.success(f"**Detected Speech Act:** {act}")
        st.info(f"**Definition:** {desc}")
        st.caption("Categorizing speech acts allows dialogue systems to know what type of *action* they are expected to perform in return!")
