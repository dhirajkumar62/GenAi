import streamlit as st
import json
from core import analyze_movie

# Page Config
st.set_page_config(
    page_title="MovieSage AI",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a professional look
st.markdown("""
<style>
    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 1.5rem;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.title("🎬 MovieSage AI")
    st.info("Extract key information, generate summaries, and analyze sentiment from any movie description using the power of **Mistral AI**.")
    
    st.divider()
    
    st.markdown("### How it works")
    st.markdown("1. 📋 **Paste** a movie paragraph\n2. 🤖 **Analyze** with Mistral AI\n3. 📊 **View** the extracted structured data")
    
    st.divider()
    
    st.markdown("### Need an example?")
    if st.button("Load Example Paragraph", use_container_width=True):
        st.session_state.example_text = "Inception is a 2010 science fiction action film written and directed by Christopher Nolan, who also produced the film with Emma Thomas, his wife. The film stars Leonardo DiCaprio as a professional thief who steals information by infiltrating the subconscious of his targets. He is offered a chance to have his criminal history erased as payment for the implantation of another person's idea into a target's subconscious. The ensemble cast includes Ken Watanabe, Joseph Gordon-Levitt, Marion Cotillard, Elliot Page, Tom Hardy, Dileep Rao, Cillian Murphy, Tom Berenger, and Michael Caine."
    elif "example_text" not in st.session_state:
        st.session_state.example_text = ""

# --- Main Interface ---
st.title("🎬 MovieSage AI")
st.markdown("#### Professional Movie Information Extractor")
st.write("") # Spacer

# Create a clean two-column layout
col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown("### 📥 Input Data")
    movie_para = st.text_area(
        "Enter Movie Description",
        value=st.session_state.example_text,
        height=350,
        placeholder="Paste a movie description or plot summary here...",
        label_visibility="collapsed"
    )
    
    analyze_btn = st.button("✨ Analyze Movie", type="primary", use_container_width=True)

with col2:
    st.markdown("### 📤 Extraction Results")
    
    if analyze_btn:
        if movie_para.strip() == "":
            st.warning("⚠️ Please enter a movie paragraph to analyze.")
        else:
            with st.spinner("🧠 Analyzing with Mistral AI..."):
                try:
                    # Call our core Mistral logic
                    result = analyze_movie(movie_para)
                    
                    try:
                        # Attempt to parse the JSON returned by the model
                        json_data = json.loads(result)
                        
                        st.success("✅ Analysis Completed Successfully")
                        
                        # Use Tabs to separate Visual UI from Raw JSON
                        tab1, tab2 = st.tabs(["📊 Dashboard View", "💻 Raw JSON"])
                        
                        with tab1:
                            st.markdown(f"### {json_data.get('title', 'Unknown Title')}")
                            
                            # Metrics Row
                            m1, m2, m3 = st.columns(3)
                            m1.metric("Genre", json_data.get('genre', '-'))
                            m2.metric("Release Year", json_data.get('release_year', '-'))
                            m3.metric("Sentiment", str(json_data.get('sentiment', '-')).title())
                            
                            st.divider()
                            
                            st.markdown(f"**🎬 Director:** {json_data.get('director', '-')}")
                            st.markdown(f"**🌍 Language:** {json_data.get('language', '-')}")
                            st.markdown(f"**⭐ Rating:** {json_data.get('rating', '-')}")
                            
                            st.markdown("#### 📖 Summary")
                            st.info(json_data.get('summary', 'No summary available.'))
                            
                            st.markdown("#### 🎭 Main Characters")
                            chars = json_data.get('main_characters', [])
                            if isinstance(chars, list):
                                for char in chars:
                                    st.markdown(f"- {char}")
                            else:
                                st.write(chars)
                                
                        with tab2:
                            st.json(json_data)
                            
                    except json.JSONDecodeError:
                        # If parsing fails, fall back to raw output
                        st.warning("Could not parse JSON. Showing raw model output:")
                        st.code(result, language="json")
                        
                except Exception as e:
                    st.error(f"An error occurred during analysis: {e}")
    else:
        # Empty state
        st.info("👈 Enter a movie description and click **Analyze Movie** to see the results dynamically structured here.")