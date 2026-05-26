from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import re
import random

st.title("💬 Real-World Dialogue Systems")
st.markdown("Dialogue Systems (Bots) fall into two main categories: **Task-Oriented** (designed to help you complete a specific task) and **Open-Domain** (designed to chat with you). Try interacting with the two different real-world bot architectures below!")

# Select bot type
bot_type = st.radio("Select Bot Architecture:", ["🛒 Customer Support Bot (Task-Oriented)", "🛋️ Therapy Bot - ELIZA (Open-Domain)"], horizontal=True)

st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    
# Change greeting based on bot type
if bot_type.startswith("🛒") and "support_greeted" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hello! I am the automated support assistant. I can help you with **Order Status**, **Refunds**, or **Store Hours**. How can I help you today?"}]
    st.session_state.support_greeted = True
    st.session_state.eliza_greeted = False
elif bot_type.startswith("🛋️") and not st.session_state.get("eliza_greeted", False):
    st.session_state.messages = [{"role": "assistant", "content": "Hello. I am ELIZA. How are you feeling today?"}]
    st.session_state.eliza_greeted = True
    st.session_state.support_greeted = False

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- BOT LOGIC ENGINES ---

def support_bot_logic(user_input):
    """Real-world Task-Oriented Bot using Intent Classification and Entity Extraction via Regex."""
    lower_input = user_input.lower()
    
    # Intent: Check Order Status
    if any(word in lower_input for word in ["order", "shipping", "track", "package", "where is"]):
        # Try to extract a fake order number (e.g. 5 digits)
        order_num = re.search(r'\b\d{5,}\b', lower_input)
        if order_num:
            return f"I found order #{order_num.group()}. It is currently **in transit** and should arrive in 2-3 business days. Is there anything else you need?"
        else:
            return "I can help you track your order! Please provide your 5-digit Order Number."
            
    # Intent: Refund / Return
    elif any(word in lower_input for word in ["refund", "return", "broken", "money back", "cancel"]):
        return "I'm sorry to hear you need a refund. You can return any item within 30 days of purchase. Would you like me to generate a return shipping label for you?"
        
    # Intent: Store Hours
    elif any(word in lower_input for word in ["hours", "open", "close", "time"]):
        return "Our physical stores are open Monday to Friday from 9 AM to 8 PM, and weekends from 10 AM to 6 PM."
        
    # Intent: Greeting / Gratitude
    elif any(word in lower_input for word in ["hello", "hi", "hey"]):
        return "Hello! I can assist with orders, refunds, and store hours. What do you need help with?"
    elif any(word in lower_input for word in ["thank", "thanks"]):
        return "You're very welcome! Let me know if you need anything else."
        
    # Fallback
    else:
        return "I'm sorry, I didn't quite catch that. I am programmed to help with **Orders**, **Refunds**, and **Store Hours**. Can you rephrase your request?"

def eliza_bot_logic(user_input):
    """Real-world Rogerian Therapy Bot using structural transformations."""
    lower_input = user_input.lower()
    
    # Transformation Rules
    if re.match(r'.*i need (.*)', lower_input):
        match = re.match(r'.*i need (.*)', lower_input).group(1)
        return f"Why do you need {match}?"
    elif re.match(r'.*i am (.*)', lower_input):
        match = re.match(r'.*i am (.*)', lower_input).group(1)
        return f"How long have you been {match}?"
    elif re.match(r'.*i feel (.*)', lower_input):
        match = re.match(r'.*i feel (.*)', lower_input).group(1)
        return f"Tell me more about feeling {match}."
    elif re.match(r'.*my (.*) is (.*)', lower_input):
        match1 = re.match(r'.*my (.*) is (.*)', lower_input).group(1)
        match2 = re.match(r'.*my (.*) is (.*)', lower_input).group(2)
        return f"Why do you say your {match1} is {match2}?"
    elif "mother" in lower_input or "father" in lower_input or "family" in lower_input:
        return "Tell me more about your family."
    elif "yes" in lower_input:
        return "You seem quite positive."
    elif "no" in lower_input:
        return "Why not?"
    else:
        responses = [
            "Please tell me more.",
            "Let's change focus a bit... tell me about your childhood.",
            "Can you elaborate on that?",
            "Why do you say that?",
            "I see. How does that make you feel?",
            "Very interesting."
        ]
        return random.choice(responses)

# --- CHAT INPUT ---

if prompt := st.chat_input("Type your message here..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate response
    if bot_type.startswith("🛒"):
        response = support_bot_logic(prompt)
    else:
        response = eliza_bot_logic(prompt)
        
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})
