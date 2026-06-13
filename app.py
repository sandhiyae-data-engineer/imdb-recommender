import streamlit as st
from preprocess import load_and_clean_data
from recommender import build_model, recommend_movies

# ── Page config ──────────────────────────────────────────
st.set_page_config(
    page_title="🎬 IMDb Movie Recommender",
    page_icon="🎬",
    layout="wide"
)

# ── Load data and model once (cached for speed) ──────────
@st.cache_data
def load_everything():
    df = load_and_clean_data()
    vectorizer, tfidf_matrix = build_model(df)
    return df, vectorizer, tfidf_matrix

df, vectorizer, tfidf_matrix = load_everything()

# ── Header ───────────────────────────────────────────────
st.title("🎬 IMDb Movie Recommendation System")
st.markdown("Find movies similar to a storyline you describe!")
st.divider()

# ── Sidebar ──────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    top_n = st.slider("Number of recommendations", 1, 10, 5)
    st.markdown("---")
    st.info(f"📦 Dataset contains **{len(df)} movies**")

# ── Main Input ───────────────────────────────────────────
st.subheader("📝 Enter a Movie Storyline")
user_input = st.text_area(
    "Describe a plot or storyline:",
    placeholder="e.g. A young hero fights evil forces to save the world...",
    height=120
)

col1, col2, col3 = st.columns([1, 1, 3])
with col1:
    search_btn = st.button("🔍 Find Movies", type="primary")
with col2:
    clear_btn = st.button("🗑️ Clear")

# ── Results ──────────────────────────────────────────────
if search_btn:
    if not user_input.strip():
        st.warning("⚠️ Please enter a storyline first!")
    else:
        with st.spinner("Finding similar movies..."):
            results = recommend_movies(
                user_input, df, vectorizer, tfidf_matrix, top_n=top_n
            )
        
        st.divider()
        st.subheader(f"🎯 Top {top_n} Recommended Movies")
        
        for i, movie in enumerate(results, 1):
            with st.container():
                col_rank, col_info = st.columns([0.5, 9.5])
                with col_rank:
                    st.markdown(f"### {i}")
                with col_info:
                    st.markdown(f"**🎬 {movie['Movie Name']}**")
                    st.caption(f"Similarity Score: {movie['Similarity Score']}")
                    st.write(movie['Storyline'])
                st.divider()

# ── Footer ───────────────────────────────────────────────
st.markdown(
    "<center>Built with ❤️ using Streamlit | IMDb 2024 Movies</center>",
    unsafe_allow_html=True
)