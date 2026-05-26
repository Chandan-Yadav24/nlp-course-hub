from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st

st.title("Statistical Parsing Basics")

st.markdown("""
**Statistical parsing** refers to the use of statistical models and machine learning techniques to automatically analyze the syntactic structure of natural language sentences. 

Unlike rule-based parsing approaches, which rely on handcrafted grammatical rules, statistical parsing learns patterns and structures directly from annotated data, such as *treebanks*, using probabilistic models.
""")

st.divider()

st.header("Basics of Statistical Parsing")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **1. Annotated Data**
    Statistical parsing requires a corpus of text data annotated with syntactic structures, typically in the form of parse trees or dependency structures. These annotations serve as training data for the statistical models.
    
    **2. Probabilistic Models**
    It relies on probabilistic models to capture the likelihood of different syntactic structures given input sentences. These models assign probabilities to parse trees based on the observed frequencies of different structures in the training data.
    
    **3. Features**
    Models use a variety of features derived from input sentences and their corresponding parse trees to make predictions. These include lexical information (e.g., word identities), syntactic features (e.g., parse tree nodes), and contextual information (e.g., neighboring words).
    """)

with col2:
    st.markdown("""
    **4. Machine Learning Algorithms**
    Models are trained using algorithms such as Maximum Likelihood Estimation (MLE), Maximum Entropy Modeling, Conditional Random Fields (CRFs), or Neural Networks. These learn the parameters from the annotated training data.
    
    **5. Parsing Algorithms**
    Once trained, models parse new, unseen sentences by selecting the most likely syntactic structures based on learned probabilities. Common algorithms include *Probabilistic CKY parsing* for constituency parsing and *shift-reduce parsing* for dependency parsing.
    
    **6. Evaluation**
    Performance is evaluated using standard metrics such as Accuracy, Precision, Recall, and F1 score. These measure how well the predicted syntactic structures match the gold-standard annotations in the test data.
    """)

st.info("Statistical parsing has been widely applied in natural language processing tasks such as syntactic parsing, semantic parsing, and machine translation. It has proven effective for a variety of languages and domains and has led to significant advances in the automatic analysis of natural language syntax.")

st.divider()

st.header("💻 Interactive Practical: Statistical Ambiguity Resolver")
st.markdown("Natural languages are full of structural ambiguities. Let's see how a Statistical Parser uses **Probabilistic Context-Free Grammars (PCFG)** to resolve the ambiguity of the classic sentence: *'I shot an elephant in my pajamas.'*")
st.caption("Did *you* shoot the elephant while wearing pajamas? Or did you shoot an elephant *that was wearing* your pajamas?")

with st.container(border=True):
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("Tree A: You are in Pajamas")
        st.write("The prepositional phrase (PP) attaches to the Verb Phrase (VP).")
        st.code("(S (NP I) (VP (V shot) (NP an elephant) (PP in my pajamas)))")
        prob_a = st.slider("Probability of PP attaching to Verb (VP -> V NP PP)", 0.0, 1.0, 0.85)
        
    with col4:
        st.subheader("Tree B: Elephant in Pajamas")
        st.write("The prepositional phrase (PP) attaches to the Noun Phrase (NP).")
        st.code("(S (NP I) (VP (V shot) (NP (NP an elephant) (PP in my pajamas))))")
        prob_b = st.slider("Probability of PP attaching to Noun (NP -> NP PP)", 0.0, 1.0, 0.15)
        
    st.write("---")
    if st.button("Evaluate Statistical Parse"):
        # Mock calculation. In a real PCFG, the total probability is the product of all rules in the tree.
        # We assume the rest of the tree rules share the same probability baseline.
        base_prob = 0.005 
        final_a = base_prob * prob_a
        final_b = base_prob * prob_b
        
        st.write(f"**Total Probability of Tree A:** `{final_a:.5f}`")
        st.write(f"**Total Probability of Tree B:** `{final_b:.5f}`")
        
        if final_a > final_b:
            st.success("🏆 **The Statistical Parser chooses Tree A!** Based on the training corpus (Treebank), it is statistically much more likely for a person to wear pajamas than an elephant.")
        elif final_b > final_a:
            st.warning("🏆 **The Statistical Parser chooses Tree B!** You've adjusted the probabilities such that elephants wearing pajamas is a common occurrence in your training data!")
        else:
            st.info("It's a tie! Both structures are equally probable in this strange corpus.")
