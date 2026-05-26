import streamlit as st
import streamlit.components.v1 as components

def setup_seo(
    title="NLP Course Hub - Learn Natural Language Processing",
    description="An interactive, comprehensive, and hands-on learning environment for Natural Language Processing. Explore Sentiment Analysis, NER, Transformers, and more.",
    keywords="NLP, Natural Language Processing, Streamlit, Python, spaCy, NLTK, Machine Learning, Text Analysis, NLP Course, Learn NLP, AI",
    url="https://nlp-course.streamlit.app/",
    author="Chandan",
    image="https://raw.githubusercontent.com/yourusername/nlp-course-hub/main/assets/nlp_course_hub_hero.png"
):
    """
    Acts as a custom SEO library to inject meta tags into the Streamlit app's HTML head.
    """
    seo_html = f"""
    <script>
        // SEO Meta Tags Injection script
        const head = document.head;
        
        // Helper function to create or update meta tags
        function setMeta(name, content, isProperty = false) {{
            let selector = isProperty ? `meta[property="${{name}}"]` : `meta[name="${{name}}"]`;
            let meta = document.querySelector(selector);
            if (!meta) {{
                meta = document.createElement('meta');
                if (isProperty) {{
                    meta.setAttribute('property', name);
                }} else {{
                    meta.setAttribute('name', name);
                }}
                head.appendChild(meta);
            }}
            meta.setAttribute('content', content);
        }}

        // Standard SEO tags
        setMeta('description', '{description}');
        setMeta('keywords', '{keywords}');
        setMeta('author', '{author}');
        
        // Open Graph / Facebook (for social sharing & better SEO indexing)
        setMeta('og:type', 'website', true);
        setMeta('og:url', '{url}', true);
        setMeta('og:title', '{title}', true);
        setMeta('og:description', '{description}', true);
        setMeta('og:image', '{image}', true);
        
        // Twitter
        setMeta('twitter:card', 'summary_large_image');
        setMeta('twitter:url', '{url}');
        setMeta('twitter:title', '{title}');
        setMeta('twitter:description', '{description}');
        setMeta('twitter:image', '{image}');
    </script>
    """
    # Inject the HTML component (height=0 makes it invisible)
    components.html(seo_html, height=0, width=0)
