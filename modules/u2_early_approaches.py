from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import pandas as pd

st.title("Early Approaches: Rule-based & TBL")

st.markdown("""
Early approaches to natural language processing (NLP) often relied on rule-based methods and transformation-based learning (TBL) for tasks such as part-of-speech tagging, parsing, and machine translation. Here's an overview of these two approaches:
""")

image1_path = "assets/early_approaches_nlp.png"
if os.path.exists(image1_path):
    st.image(image1_path, use_container_width=True, caption="Rule-Based Systems vs Transformation-Based Learning")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("1. Rule-based Approaches")
    st.markdown("""
    Rule-based methods in NLP involve crafting linguistic rules or patterns based on expert knowledge of the language's grammar and syntax. These rules are designed to capture regularities and patterns in language usage and are often handcrafted by linguists or domain experts.
    
    For example, a rule-based part-of-speech tagger might use a set of rules to determine the part of speech of a word based on its suffix, context, or neighboring words. Similarly, a rule-based parser might use syntactic rules to parse sentences into structured representations like parse trees.
    
    #### Advantages:
    1. **Transparency:** Rule-based systems are transparent and interpretable since the rules are explicitly defined and can be inspected by humans.
    2. **Fine-grained Control:** They offer fine-grained control over the NLP pipeline, allowing developers to tailor the behavior to specific linguistic phenomena or domains.
    3. **Domain-specific Knowledge:** They can incorporate domain-specific knowledge and linguistic insights, making them suitable for specialized applications.
    
    #### Limitations:
    1. **Labor-intensive:** Crafting and maintaining linguistic rules can be labor-intensive and time-consuming, especially for languages with complex grammar or ambiguous rules.
    2. **Brittleness:** Rule-based systems may struggle with handling exceptions, irregularities, or nuances in language usage that are not explicitly covered by the rules.
    3. **Scalability:** They may not scale well to large datasets or handle the variability and diversity of real-world text data.
    """)

with col2:
    st.header("2. Transformation-Based Learning (TBL)")
    st.markdown("""
    Transformation-based learning (TBL) is a machine learning technique that learns a sequence of transformations to improve the performance of a model on a given task. In the context of NLP, TBL has been used for tasks such as part-of-speech tagging and machine translation.
    
    In TBL, a model starts with an initial set of rules or features and iteratively applies transformations to improve its performance. These transformations are learned from annotated data, where the model observes pairs of input-output examples and learns to adjust its rules or features accordingly.
    
    #### Advantages:
    1. **Automatic Learning:** TBL automatically learns transformations from annotated data, reducing the need for manual rule crafting and domain expertise.
    2. **Adaptability:** TBL can adapt to the specific characteristics of the data and improve its performance over time through iterative learning.
    3. **Scalability:** TBL can scale to large datasets and handle the variability and complexity of real-world text data.
    
    #### Limitations:
    1. **Data Dependency:** TBL relies on annotated data for learning transformations, which may limit its applicability in low-resource or specialized domains where annotated data is scarce.
    2. **Generalization:** TBL may struggle with generalizing learned transformations to unseen data or handling rare or out-of-distribution examples.
    """)

st.info("Overall, both rule-based methods and TBL have been influential in the early development of NLP systems, providing insights into how to tackle complex language understanding tasks. While newer approaches based on deep learning have gained prominence in recent years, rule-based methods and TBL continue to be relevant in certain contexts, especially for tasks that require explicit linguistic knowledge or interpretability.")

st.divider()

st.header("💻 Interactive Practical: Rule-Based POS Tagger Simulator")
st.markdown("Let's simulate a very basic **Rule-Based System**! We have hardcoded a few simple 'IF-THEN' rules. Type some words below to see the rules in action and observe the 'brittleness' of this early approach.")

with st.container(border=True):
    col3, col4 = st.columns([1, 2])
    
    with col3:
        st.write("### The Hardcoded Rules:")
        st.code("""
IF word ends in 'ing':
    return "VERB (VBG)"
ELSE IF word ends in 'ly':
    return "ADVERB (RB)"
ELSE IF word ends in 's':
    return "PLURAL NOUN (NNS)"
ELSE IF word is in [the, a, an]:
    return "DETERMINER (DT)"
ELSE:
    return "NOUN (NN) [Default]"
        """, language="python")
        
    with col4:
        user_text = st.text_input("Enter a few words to test the rule engine:", value="running quickly towards the dogs")
        
        if st.button("Run Rule Engine"):
            if user_text:
                words = user_text.strip().split()
                results = []
                
                for w in words:
                    w_lower = w.lower()
                    
                    # Rule-based logic
                    if w_lower.endswith("ing"):
                        pos = "VERB (VBG)"
                        rule_used = "Ends in 'ing'"
                    elif w_lower.endswith("ly"):
                        pos = "ADVERB (RB)"
                        rule_used = "Ends in 'ly'"
                    elif w_lower.endswith("s"):
                        pos = "PLURAL NOUN (NNS)"
                        rule_used = "Ends in 's'"
                    elif w_lower in ["the", "a", "an"]:
                        pos = "DETERMINER (DT)"
                        rule_used = "Exact match list"
                    else:
                        pos = "NOUN (NN)"
                        rule_used = "Default Rule"
                        
                    results.append({"Word": w, "Predicted POS": pos, "Rule Triggered": rule_used})
                    
                st.dataframe(pd.DataFrame(results), use_container_width=True, hide_index=True)
                
                st.write("### Why Rule-Based Systems are Brittle:")
                st.markdown("Notice what happens if you type **'bring'** (a verb, but ends in 'ing' naturally), or **'always'** (an adverb, but ends in 's'). The rigid rules will blindly mistag them! This is why NLP evolved to use contextual models.")
            else:
                st.warning("Please enter some words.")
