import streamlit as st
import pickle
import requests
from datetime import datetime

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="Netflix Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CUSTOM CSS (Netflix Vibes) ---------------- #
st.markdown("""
<style>
    /* Dark Netflix Theme */
    .stApp {
        background-color: #141414;
        color: #ffffff;
    }
    
    header {visibility: hidden;}
    
    /* Hero Title */
    .hero-title {
        font-size: 4.5rem;
        font-weight: 900;
        background: linear-gradient(90deg, #E50914, #ff4d4d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin: 20px 0 8px 0;
        text-shadow: 0 4px 20px rgba(229, 9, 20, 0.3);
    }
    
    .hero-subtitle {
        text-align: center;
        font-size: 1.4rem;
        color: #b3b3b3;
        margin-bottom: 40px;
    }

    /* Search / Select */
    div[data-baseweb="select"] {
        background-color: #221f1f !important;
        border: 2px solid #333 !important;
        border-radius: 12px;
    }
    
    /* Big Red Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #E50914, #f40612);
        color: white;
        font-size: 1.4rem;
        font-weight: bold;
        height: 65px;
        border-radius: 12px;
        border: none;
        box-shadow: 0 8px 20px rgba(229, 9, 20, 0.4);
        transition: all 0.3s;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.03);
        box-shadow: 0 12px 25px rgba(229, 9, 20, 0.6);
    }

    /* Movie Cards */
    .movie-card {
        background-color: #221f1f;
        border-radius: 16px;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        border: 1px solid #333;
        height: 100%;
    }
    
    .movie-card:hover {
        transform: scale(1.05) translateY(-8px);
        box-shadow: 0 20px 40px rgba(229, 9, 20, 0.3);
        border-color: #E50914;
    }
    
    .movie-poster {
        border-radius: 16px 16px 0 0;
        transition: all 0.4s;
    }
    
    .movie-card:hover .movie-poster {
        filter: brightness(1.1);
    }
    
    .movie-title {
        font-size: 1.1rem;
        font-weight: 600;
        padding: 12px 10px 8px;
        text-align: center;
        min-height: 68px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ---------------- #
@st.cache_data
def load_data():
    try:
        movies = pickle.load(open('movies.pkl', 'rb'))
        similarity = pickle.load(open('similarity.pkl', 'rb'))
        return movies, similarity
    except FileNotFoundError:
        st.error("Missing data files! Make sure 'movies.pkl' and 'similarity.pkl' are in the same folder.")
        st.stop()

movies, similarity = load_data()

# ---------------- POSTER FUNCTION ---------------- #
@st.cache_data(show_spinner=False)
def fetch_poster(movie_name):
    api_key = "e7782eea"  # Note: Consider moving this to st.secrets in production
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={api_key}"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        return data.get('Poster', "https://via.placeholder.com/300x450?text=No+Image")
    except:
        return "https://via.placeholder.com/300x450?text=No+Image"

# ---------------- RECOMMEND FUNCTION ---------------- #
def recommend(movie):
    index = movies[movies['original_title'] == movie].index[0]
    distances = similarity[index]
    
    # Grab exactly 5 movies to match the 5 UI columns
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    recommended_posters = []
    
    for i in movie_list:
        title = movies.iloc[i[0]].original_title
        recommended_movies.append(title)
        recommended_posters.append(fetch_poster(title))
    
    return recommended_movies, recommended_posters

# ---------------- HERO SECTION ---------------- #
col1, col2, col3 = st.columns([1, 3, 1])
with col2:
    st.markdown("<h1 class='hero-title'>NETFLIX</h1>", unsafe_allow_html=True)
    st.markdown("<p class='hero-subtitle'>What are we watching tonight? 🍿</p>", unsafe_allow_html=True)

# ---------------- MAIN INPUT ---------------- #
st.markdown("### Search for a movie you love")

selected_movie = st.selectbox(
    "",
    movies['original_title'].values,
    label_visibility="collapsed"
)

# ---------------- RECOMMEND BUTTON ---------------- #
if st.button("🎬 Get Recommendations", type="primary"):
    with st.spinner("Finding movies you'll love..."):
        names, posters = recommend(selected_movie)

    st.success(f"🔥 Because you watched **{selected_movie}**", icon="🎯")
    
    # Display recommendations
    cols = st.columns(5)
    for col, name, poster in zip(cols, names, posters):
        with col:
            st.markdown("<div class='movie-card'>", unsafe_allow_html=True)
            st.image(poster, use_container_width=True)  # FIXED HERE
            st.markdown(f"<div class='movie-title'>{name}</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

# ---------------- EXTRA FUN SECTIONS ---------------- #
st.markdown("---")

tab1, tab2 = st.tabs(["🔥 Trending Right Now", "🎲 Surprise Me"])

with tab1:
    st.subheader("Trending This Week")
    trending = movies.sample(5)  # Fetching 5 to match the 5 columns cleanly
    cols = st.columns(5)
    
    for col, (_, movie) in zip(cols, trending.iterrows()):
        with col:
            st.image(fetch_poster(movie['original_title']), use_container_width=True) # FIXED HERE
            st.caption(movie['original_title'])

with tab2:
    st.subheader("Feeling Lucky?")
    if st.button("Surprise Me! 🎲"):
        random_movie = movies.sample(1)['original_title'].values[0]
        st.info(f"How about **{random_movie}**?")
        names, posters = recommend(random_movie)
        
        cols = st.columns(5)
        for col, name, poster in zip(cols, names, posters):
            with col:
                st.image(poster, use_container_width=True) # FIXED HERE
                st.caption(name)

# ---------------- SIDEBAR ---------------- #
with st.sidebar:
    st.header("🎨 Customize")
    st.markdown("**Theme**")
    st.success("Dark Netflix Mode ✓")
    
    st.markdown("**Tips**")
    st.info("""
    - Hover over posters for cool effects  
    - Try different movies  
    - Come back daily for fresh recs!
    """)
    
    st.caption(f"Built with love for movie lovers | {datetime.now().year}")