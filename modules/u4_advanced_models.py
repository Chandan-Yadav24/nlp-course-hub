from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import time

st.title("LSTM & BERT Models")

st.markdown("""
Natural Language Processing took massive leaps forward with the introduction of advanced deep learning architectures designed to handle context management and bidirectional understanding.
""")

st.divider()

st.header("1. Long Short-Term Memory (LSTM)")
st.markdown("""
LSTMs divide the context management problem into two sub-problems: **removing** information no longer needed, and **adding** information likely to be needed later. 

Rather than hard-coding a strategy, LSTMs use specialized neural units called **Gates**. These gates use sigmoid activation functions (pushing outputs to 0 or 1) to act like binary masks—allowing useful information to pass through while erasing useless noise.
""")

col1, col2, col3 = st.columns(3)

with col1:
    st.info("**1. Forget Gate**\nDeletes information from the context that is no longer needed using a weighted sum passed through a sigmoid mask.")
with col2:
    st.success("**2. Add Gate**\nSelects new information to add to the current context vector from the current input.")
with col3:
    st.warning("**3. Final (Output) Gate**\nDecides what information is required for the current hidden state vs what is preserved for the future.")

st.divider()

st.header("2. Bidirectional Encoder Representations from Transformers (BERT)")
st.markdown("""
BERT fundamentally changed NLP by reading text **bidirectionally** (left-to-right AND right-to-left simultaneously). It uses a two-step framework: **Pre-training** on massive unlabeled data, and **Fine-tuning** on specific downstream tasks.

### Input Representations
BERT handles single sentences or pairs (like Question & Answer).
* **`[CLS]` Token:** Always the first token. Used as the aggregate representation for classification tasks.
* **`[SEP]` Token:** Separates two distinct sentences.
""")

col4, col5 = st.columns(2)
with col4:
    st.subheader("Task #1: Masked LM (MLM)")
    st.markdown("Because BERT is bidirectional, a word could theoretically 'see itself'. To prevent this, BERT masks 15% of the input tokens at random (replacing them with `[MASK]`) and forces the model to predict what the missing word is based purely on context.")
with col5:
    st.subheader("Task #2: Next Sentence Prediction (NSP)")
    st.markdown("To understand sentence relationships for tasks like Q&A, BERT is trained to predict if Sentence B logically follows Sentence A, or if it is just a random sentence from the corpus.")

st.divider()

st.header("💻 Interactive Practical: Masked LM Simulator")
st.markdown("Let's see how BERT pre-trains using MLM! Type a sentence and replace one word with `[MASK]`. The model will try to predict the missing word based on the bidirectional context.")

with st.container(border=True):
    user_masked = st.text_input("Enter a sentence with a [MASK] token:", value="The chef grabbed a knife to [MASK] the vegetables.")
    
    if st.button("Predict Mask", type="primary"):
        st.write("---")
        with st.spinner("Analyzing bidirectional context..."):
            time.sleep(1)
            
        lower_input = user_masked.lower()
        if "[mask]" not in lower_input:
            st.error("Please ensure your sentence contains the exact string '[MASK]'.")
        else:
            # Mock BERT MLM logic
            if "chef" in lower_input or "vegetable" in lower_input or "knife" in lower_input:
                predictions = ["cut (98%)", "chop (92%)", "slice (88%)"]
            elif "cat" in lower_input or "dog" in lower_input:
                predictions = ["pet (85%)", "feed (70%)", "chase (60%)"]
            elif "weather" in lower_input or "rain" in lower_input:
                predictions = ["stop (75%)", "predict (65%)", "watch (50%)"]
            else:
                predictions = ["do (40%)", "see (35%)", "make (30%)"]
                
            st.success("**Top BERT Predictions for `[MASK]`:**")
            st.markdown(f"1. **{predictions[0]}**")
            st.markdown(f"2. {predictions[1]}")
            st.markdown(f"3. {predictions[2]}")
            st.caption("*Notice how the model looks at the words BOTH before and after the mask to calculate statistical probability!*")
