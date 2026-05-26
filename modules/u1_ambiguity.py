from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import os
import nltk
from nltk.wsd import lesk
from nltk.tokenize import word_tokenize

# Make sure wordnet is downloaded and loaded safely for the practical
@st.cache_resource
def init_nltk():
    nltk.download('wordnet', quiet=True)
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    from nltk.corpus import wordnet
    wordnet.ensure_loaded()

init_nltk()

st.title("Difficulty of NLP & Ambiguity")

st.markdown("""
### 📑 Index
* [1. The Challenge of Ambiguity](#the-challenge-of-ambiguity)
* [2. Types of Ambiguity](#types-of-ambiguity)
* [3. Other Difficulties in NLP](#other-difficulties-in-nlp)
* [💻 **Interactive Practical: Resolving Lexical Ambiguity**](#interactive-practical-resolving-lexical-ambiguity)
""")

st.divider()

image_path = "assets/nlp_ambiguity.png"
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True, caption="The complexity of branching logic and semantic ambiguity in NLP")

st.markdown('<a id="the-challenge-of-ambiguity"></a>', unsafe_allow_html=True)
st.header("The Challenge of Ambiguity")
st.markdown("""
Natural Language Processing faces significant challenges because human language is highly complex, flexible, irregular, and context-dependent. The most prominent difficulty in NLP is the inherent **ambiguity** of natural language, which occurs when a word, phrase, or sentence has more than one possible interpretation. Most tasks in speech and language processing can essentially be viewed as attempts to resolve ambiguity at different linguistic levels.
""")

st.markdown('<a id="types-of-ambiguity"></a>', unsafe_allow_html=True)
st.header("Types of Ambiguity")
st.markdown("""
The primary types of ambiguity that complicate NLP include:

*   **Lexical Ambiguity:** This arises when a single word has multiple meanings depending on its context. For instance, the word "bank" can refer to a financial institution or the side of a river, and "bat" can mean a flying mammal or a piece of sports equipment. 
*   **Syntactic (or Structural) Ambiguity:** This occurs when a sentence can be parsed into multiple valid grammatical structures. A classic example is *"I saw the man with a telescope"*—it is unclear whether the speaker used a telescope to see the man, or if the man being seen was holding a telescope. Another famous example is *"One morning I shot an elephant in my pajamas"*. This type of ambiguity can cause the number of potential parse trees for a complex sentence to grow exponentially.
*   **Semantic Ambiguity:** This happens when a sentence's grammatical structure is clear, but its actual meaning remains open to different interpretations. For example, *"The chicken is ready to eat"* could mean the chicken is fully cooked and ready to be eaten, or that the live chicken is ready to consume food. 
*   **Pragmatic Ambiguity:** This type is driven by a lack of real-world context. For example, the sentence *"Can you pass the salt?"* is literally a question about someone's physical ability, but pragmatically it is an actionable request.
""")

st.markdown('<a id="other-difficulties-in-nlp"></a>', unsafe_allow_html=True)
st.header("Other Difficulties in NLP")
st.markdown("""
Beyond ambiguity, there are several other factors that make NLP difficult:

*   **Anaphora and Coreference Resolution:** It is highly challenging for machines to accurately determine which previously mentioned entities specific pronouns refer back to.
*   **Ambiguity in Speech:** Spoken language introduces additional hurdles, such as homophones (words that sound identical but mean different things) and natural speech disfluencies (like "um" or "uh").
*   **Cultural and Linguistic Nuances:** Nuances like idiomatic expressions, metaphors, sarcasm, and humor require deep cultural and domain-specific knowledge to be processed correctly, as literal translations or interpretations often fail.
*   **Spelling Errors:** Typographical errors, misspellings, and informal communication (like social media text) can easily break traditional NLP rules and reduce system performance.

While humans naturally resolve these issues using vast world knowledge and context, replicating this computationally is a massive challenge. Ambiguity and linguistic complexity directly impact the performance of downstream NLP applications like machine translation, speech recognition, question answering, and text summarization. To address these difficulties, modern systems increasingly rely on context analysis, large-scale statistical models, and deep learning algorithms.
""")

st.divider()

st.markdown('<a id="interactive-practical-resolving-lexical-ambiguity"></a>', unsafe_allow_html=True)
st.header("💻 Interactive Practical: Resolving Lexical Ambiguity")
st.markdown("""
Let's see how NLP attempts to solve **Lexical Ambiguity** (a word having multiple meanings) using an algorithm called **Word Sense Disambiguation (WSD)**. We will use the *Lesk Algorithm*, which compares the dictionary definition of the word's senses with the surrounding context words in the sentence.

Try entering two different sentences using the word **bank**:
1. "I deposited my money in the bank."
2. "I sat by the river bank."
""")

target_word = st.text_input("Enter the ambiguous target word:", value="bank")
user_sentence = st.text_input("Enter a sentence containing the target word:", value="I deposited my money in the bank.")

if st.button("Disambiguate Meaning"):
    if target_word and user_sentence:
        tokens = word_tokenize(user_sentence)
        if target_word.lower() not in [t.lower() for t in tokens]:
            st.error(f"The word '{target_word}' was not found in the sentence!")
        else:
            # Run the Lesk algorithm
            best_sense = lesk(tokens, target_word.lower())
            
            if best_sense:
                st.success("Algorithm executed successfully!")
                st.write(f"**Target Word:** {target_word}")
                st.write(f"**Predicted WordNet Synset (Concept):** `{best_sense.name()}`")
                st.write(f"**Dictionary Definition:** {best_sense.definition()}")
                
                st.info("The algorithm uses the surrounding words (context) to guess which dictionary definition fits best!")
            else:
                st.warning("Could not find a dictionary definition for this word.")
