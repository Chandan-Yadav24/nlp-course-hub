from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Review Questions")

st.markdown("""
Test your understanding of **Unit 4: Applications of NLP** by attempting the following questions. These cover everything from basic Chatbots to advanced BERT models, making them excellent for exam preparation!
""")

st.divider()

questions = [
    "1. What is machine translation? Explain its types.",
    "2. What is user interfaces? Explain its types.",
    "3. Define man-machine interface.",
    "4. Enlist and explain querying tutoring.",
    "5. Enlist and explain authoring system.",
    "6. Define NLP in customer service and its application.",
    "7. Define sentiment analysis, its classification levels and its types.",
    "8. Define sentiment analysis, its methodology and its application.",
    "9. Explain emotion mining and its working and application.",
    "10. Enlist and explain steps of fraud detection.",
    "11. Enlist and explain steps of SMS processing.",
    "12. Define bots and its classes.",
    "13. Present an overview of LSTM model.",
    "14. Present an overview of BERT model.",
    "15. Present an overview of conversation."
]

hints = [
    "Machine translation converts text from one language to another. Key types are Rule-based (RBMT), Statistical (SMT), and Neural (NMT).",
    "Interfaces make NLP accessible. Types include Text-based (Chatbots), Voice (Virtual Assistants), GUI, Multimodal (Smart Home), Mobile, Web, and VR/AR.",
    "It's how NLP bridges human language and rigid computer logic via three branches: Input Recognition, Processing (NLU), and Output Generation (NLG).",
    "Personalized educational AI. It involves Understanding Queries, Content Analysis, Personalization, Question Answering, and Socratic Feedback.",
    "Tools that help users create text. They involve NLU, Content Generation, Structuring, Language Enhancement, and Collaboration/Version Control.",
    "Using NLP to handle customer requests quickly and resolve 75% of poor service complaints. Applied in Social Media, E-commerce, Banking, and Telecom.",
    "Opinion mining for polarity. Scopes: Document, Sentence, Sub-sentence. Types: Graded (Stars), Emotion Detection, and Aspect-Based.",
    "Methodology: POS Tagging, Feature Extraction (N-grams), Classification (Rule-based vs ML). Apps: Brand reputation, sales forecasting, market research.",
    "Affective computing detecting deep feelings (Joy, Anger). Works via Preprocessing, DL Emotion Detection, and Feature Extraction. Apps: Mental health, HCI.",
    "Detecting illegitimate text. Steps: Preprocessing (cleaning), Feature Extraction (TF-IDF), Model Training (RNN/SVM), Evaluation, and Deployment.",
    "Processing noisy text. Steps: Text Preprocessing (noise removal), Named Entity Recognition, Intent Classification, Response Generation, and Keyword Extraction.",
    "Systems simulating unstructured human chats. Classes: Rule-based (ELIZA, PARRY), Corpus-based (Neural/Data-mined), and Hybrid architectures.",
    "Long Short-Term Memory networks manage context without hard-coding. They use Forget, Add, and Final gates (binary sigmoid masks) to keep/erase info.",
    "Bidirectional Encoder Representations from Transformers. Uses [CLS]/[SEP] tokens, pre-trained on Masked LM (MLM) and Next Sentence Prediction (NSP).",
    "The complex mechanics of human dialogue. Involves Turns, End-pointing, Speech Acts, Grounding, Subdialogues, Initiative, and Implicature."
]

st.header("Self-Assessment")
st.markdown("Try answering the questions below. If you get stuck, expand the question to reveal a conceptual hint!")

for i, q in enumerate(questions):
    with st.expander(f"**{q}**"):
        st.info(f"**Hint / Key Concept:** {hints[i]}")

st.divider()

st.header("💻 Interactive Practical: Practice Exam Simulator")
st.markdown("Want to practice typing out your answers? Use the text box below for a mock exam experience.")

with st.container(border=True):
    selected_q = st.selectbox("Select a question to practice:", questions)
    user_answer = st.text_area("Type your detailed answer here:")
    
    if st.button("Submit for self-review"):
        if len(user_answer) < 15:
            st.warning("Please type a slightly longer answer to practice properly! Explanations require detail.")
        else:
            st.success("Great job practicing! Compare your thoughts against the hint below:")
            idx = questions.index(selected_q)
            st.info(f"**Did you mention:** {hints[idx]}")
