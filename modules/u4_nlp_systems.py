from modules.ui_helper import setup_ui
setup_ui()
import streamlit as st
import pandas as pd
import time

st.title("Natural Language Systems")
st.markdown("In this module, we explore three massive NLP applications: **Database Querying, Intelligent Tutoring, and Content Authoring Systems**.")

st.divider()

st.header("1. Querying a Database (Text-to-SQL)")
st.markdown("""
Traditionally, retrieving tabular data requires writing rigid code like SQL:
```sql
SELECT City FROM city_table WHERE Country = 'china'
```
However, using feature-based grammar formalisms (like `sql0.fcfg` in NLTK), NLP can map English sentence structures directly into SQL queries! 

By parsing the syntax of a question like *"What cities are located in China?"*, the NLP engine splices the nouns and verbs into a `SELECT`, `FROM`, and `WHERE` clause, making database querying accessible to non-programmers.
""")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.header("2. Intelligent Tutoring Systems")
    st.markdown("""
    These systems provide personalized educational assistance through natural language interactions.
    
    * **Understanding Queries:** Uses NLU to determine the student's intent and confusion.
    * **Content Analysis:** Uses Topic Modeling and Text Summarization to distill long textbooks into digestible answers.
    * **Personalization:** Adapts the difficulty and feedback style based on the specific user's progress.
    * **Assessment:** Uses NLP to automatically grade written assignments and track learning analytics over time.
    * **Socratic Questioning:** The chatbot acts as a tutor, asking guiding questions rather than just giving the answer, fostering critical thinking.
    """)

with col2:
    st.header("3. Authoring Systems")
    st.markdown("""
    Authoring systems are software platforms that assist users in generating, editing, and publishing written content.
    
    * **Content Creation:** Generates templates, reports, or articles dynamically.
    * **Structuring:** Uses Entity Extraction to help users categorize and outline their thoughts.
    * **Language Enhancement:** Suggests style, tone, and vocabulary improvements.
    * **Knowledge Integration:** Links the text automatically to external APIs or databases (e.g., auto-citing sources).
    * **Collaboration:** Assists multiple authors with version control and real-time conflict resolution using semantic tracking.
    """)

st.divider()

st.header("💻 Interactive Practical: Text-to-SQL Simulator")
st.markdown("Let's simulate the famous Chat-80 NLP system! Type a natural language question about geography, and watch the NLP engine translate it into SQL to query our mock database.")

with st.container(border=True):
    mock_db = pd.DataFrame({
        "City": ["athens", "peking", "shanghai", "canton", "tokyo", "berlin"],
        "Country": ["greece", "china", "china", "china", "japan", "germany"],
        "Population (k)": [3000, 21542, 24256, 15000, 13929, 3645]
    })
    
    st.write("### 🗄️ Database: `city_table`")
    st.dataframe(mock_db, use_container_width=True, hide_index=True)
    
    question = st.selectbox(
        "Ask a Natural Language Question:", 
        [
            "What cities are located in China?",
            "What is the population of athens?",
            "Show me cities in japan.",
            "List all data for germany."
        ]
    )
    
    if st.button("Translate to SQL & Execute", type="primary"):
        st.write("---")
        with st.spinner("Parsing sentence syntax into SQL..."):
            time.sleep(1)
            
        st.success("**1. NLP Parsing Complete!**")
        
        # Mock SQL generation based on selection
        if "China" in question:
            sql = "SELECT City FROM city_table WHERE Country = 'china'"
            result = mock_db[mock_db["Country"] == "china"][["City"]]
        elif "athens" in question:
            sql = "SELECT [Population (k)] FROM city_table WHERE City = 'athens'"
            result = mock_db[mock_db["City"] == "athens"][["Population (k)"]]
        elif "japan" in question:
            sql = "SELECT City FROM city_table WHERE Country = 'japan'"
            result = mock_db[mock_db["Country"] == "japan"][["City"]]
        else:
            sql = "SELECT * FROM city_table WHERE Country = 'germany'"
            result = mock_db[mock_db["Country"] == "germany"]
            
        st.code(sql, language="sql")
        
        st.info("**2. Executing Query...**")
        st.dataframe(result, hide_index=True)
        st.caption("By tying a syntax parser to a database, NLP bridges the gap between human curiosity and rigid data storage!")
