import streamlit as st
from seo import setup_seo

st.set_page_config(
    page_title="NLP Course Hub - Learn Natural Language Processing",
    page_icon="📖",
    layout="wide"
)

# Initialize SEO for the application
setup_seo()

# Define pages and structure them into sections
pages = {
    "Unit 1: Introduction to NLP": [
        st.Page("modules/u1_intro.py", title="1. What is NLP?", icon="🧠"),
        st.Page("modules/u1_phases.py", title="2. Phases of NLP", icon="🔄"),
        st.Page("modules/u1_ambiguity.py", title="3. Ambiguity & Difficulties", icon="🧩"),
        st.Page("modules/u1_spelling.py", title="4. Spelling Errors", icon="✏️"),
        st.Page("modules/u1_grammar.py", title="5. POS & Formal Grammar", icon="📜"),
        st.Page("modules/u1_lang_model.py", title="6. Language Modelling", icon="📈"),
        st.Page("modules/u1_ngram_neural.py", title="7. N-Gram vs Neural", icon="⚖️"),
        st.Page("modules/u1_simple_ngram.py", title="8. Simple N-Gram Model", icon="🧮"),
        st.Page("modules/u1_smoothing.py", title="9. Smoothing Techniques", icon="🌊"),
        st.Page("modules/u1_evaluation.py", title="10. Evaluating Language Models", icon="📊"),
        st.Page("modules/u1_neural_network.py", title="11. Neural Network Basics", icon="🧠"),
        st.Page("modules/u1_neural_lm.py", title="12. Neural Language Model", icon="🤖"),
        st.Page("modules/u1_case_study_nlp.py", title="13. Case Study: NLM in NLP", icon="💼"),
        st.Page("modules/u1_python_libs.py", title="14. Python Libraries for NLP", icon="🐍"),
        st.Page("modules/u1_additional_concepts.py", title="15. Additional Concepts", icon="📚"),
        st.Page("modules/u1_summary.py", title="16. Unit 1 Summary", icon="📝"),
        st.Page("modules/u1_practical.py", title="17. NLTK Practicals", icon="💻"),
    ],
    "Unit 2: Morphology & Parsing": [
        st.Page("modules/u2_morphology.py", title="1. Morphology & POS", icon="🔤"),
        st.Page("modules/u2_tagset.py", title="2. Tagset", icon="🏷️"),
        st.Page("modules/u2_lemmatization.py", title="3. Lemmatization", icon="📖"),
        st.Page("modules/u2_early_approaches.py", title="4. Early Approaches", icon="⚙️"),
        st.Page("modules/u2_pos_hmm.py", title="5. POS Tagging using HMM", icon="📊"),
        st.Page("modules/u2_pos_neural.py", title="6. POS Tagging (Neural Models)", icon="🧠"),
        st.Page("modules/u2_parsing.py", title="7. Parsing Basics", icon="🌳"),
        st.Page("modules/u2_treebank.py", title="8. Treebank", icon="📁"),
        st.Page("modules/u2_cky_parsing.py", title="9. CKY Parsing", icon="📐"),
        st.Page("modules/u2_statistical_parsing.py", title="10. Statistical Parsing", icon="📈"),
        st.Page("modules/u2_pcfg.py", title="11. PCFG", icon="⚖️"),
        st.Page("modules/u2_prob_cky.py", title="12. Probabilistic CKY", icon="🧮"),
        st.Page("modules/u2_summary.py", title="13. Unit 2 Summary", icon="📝"),
    ],
    "Unit 3: Semantics & Word Embedding": [
        st.Page("modules/u3_semantics.py", title="1. Introduction to Semantics", icon="📐"),
        st.Page("modules/u3_intro_vector_semantics.py", title="2. Intro to Vector Semantics", icon="🔢"),
        st.Page("modules/u3_words_and_vectors.py", title="3. Words and Vectors", icon="🔡"),
        st.Page("modules/u3_measuring_similarity.py", title="4. Measuring Similarity", icon="📏"),
        st.Page("modules/u3_dense_vectors.py", title="5. Semantics with Dense Vectors", icon="🌌"),
        st.Page("modules/u3_lsa.py", title="6. SVD & LSA", icon="🧮"),
        st.Page("modules/u3_embeddings.py", title="7. Embeddings from Prediction", icon="🎯"),
        st.Page("modules/u3_word_sense.py", title="8. Concept of Word Sense", icon="🧠"),
        st.Page("modules/u3_wordnet.py", title="9. Introduction to WordNet", icon="🌐"),
        st.Page("modules/u3_text_representation.py", title="10. Text Representation & Vocab", icon="📚"),
        st.Page("modules/u3_summary.py", title="11. Unit 3 Summary", icon="📝"),
        st.Page("modules/u3_questions.py", title="12. Questions for Practice", icon="❓"),
    ],
    "Unit 4: Applications": [
        st.Page("modules/u4_intelligent_wp.py", title="1. Intelligent Work Processors", icon="📝"),
        st.Page("modules/u4_machine_translation.py", title="2. Machine Translation", icon="🌍"),
        st.Page("modules/u4_user_interfaces.py", title="3. User Interfaces", icon="💻"),
        st.Page("modules/u4_man_machine.py", title="4. Man-Machine Interfaces", icon="🤖"),
        st.Page("modules/u4_nlp_systems.py", title="5. NLP Systems (Query/Tutor)", icon="🎓"),
        st.Page("modules/u4_speech_customer_service.py", title="6. Speech & Customer Service", icon="🗣️"),
        st.Page("modules/u4_sentiment_analysis.py", title="7. Sentiment Analysis", icon="🎭"),
        st.Page("modules/u4_emotion_mining.py", title="8. Emotion Mining", icon="❤️"),
        st.Page("modules/u4_fraud_and_sms.py", title="9. Handling Frauds and SMS", icon="🛡️"),
        st.Page("modules/u4_chatbots.py", title="10. Chatbots", icon="💬"),
        st.Page("modules/u4_advanced_models.py", title="11. LSTM & BERT Models", icon="🧠"),
        st.Page("modules/u4_conversation.py", title="12. Human Conversation", icon="🗣️"),
        st.Page("modules/u4_questions.py", title="13. Review Questions", icon="❓"),
    ],
    "NLP Playgrounds & Tools": [
        st.Page("modules/tools_ner_pos.py", title="NER & POS Tagger", icon="🔍"),
        st.Page("modules/tools_sentiment.py", title="Sentiment Analyzer", icon="😊"),
        st.Page("modules/tools_summarizer.py", title="Text Summarizer", icon="📝"),
        st.Page("modules/tools_speech.py", title="Speech Recognition", icon="🎙️"),
        st.Page("modules/tools_fraud_sms.py", title="Fraud & SMS Detector", icon="🛡️"),
        st.Page("modules/tools_bots.py", title="Dialogue Systems (Bots)", icon="💬"),
    ]
}

# Run navigation
pg = st.navigation(pages)
pg.run()
