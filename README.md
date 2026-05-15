# 🎬 Netflix-Style Movie Recommender System

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)
![TMDb API](https://img.shields.io/badge/OMDB_API-01D277?style=for-the-badge)

A sleek, content-based movie recommendation engine featuring a custom Netflix-inspired dark theme UI. Built using Python and Streamlit, this application suggests movies based on user selections by analyzing similarities in movie metadata.

## ✨ Features

* **Netflix-Inspired UI:** A fully responsive, dark-themed interface with hover animations and modern styling.
* **Smart Recommendations:** Uses cosine similarity to recommend 5 closely related movies based on your selection.
* **Dynamic Movie Posters:** Fetches high-quality movie posters in real-time using the OMDB API.
* **Trending & Surprise Sections:** Discover trending movies or click "Surprise Me" for a random recommendation.
* **Lightning Fast:** Implements caching (`@st.cache_data`) to prevent redundant API calls and optimize loading speeds.

## 🧠 How it Works (The Machine Learning)

The recommendation engine uses a **Content-Based Filtering** approach. 
1. **Dataset:** The model is trained on the [TMDb 5000 Movie Dataset](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata).
2. **Feature Extraction:** Movie tags, genres, cast, crew, and overviews are combined and converted into vectors using techniques like `CountVectorizer` or `TF-IDF`.
3. **Similarity Matrix:** We calculate the **Cosine Similarity** between these vectors to find the mathematical distance between different movies.
4. **Export:** The processed dataframe and similarity matrix are exported as `movies.pkl` and `similarity.pkl` to be consumed by the Streamlit frontend.

## 🛠️ Tech Stack

* **Frontend:** Streamlit, Custom HTML/CSS
* **Backend/Data Science:** Python, Pandas, Scikit-Learn (Jupyter Notebook environment)
* **APIs:** OMDB API (for dynamic poster fetching)
* **Deployment:** Localhost (Ready for Streamlit Community Cloud)

## 🚀 Run it Locally

### Prerequisites
Make sure you have Python 3.8+ installed. You will also need a free API key from [OMDB](https://www.omdbapi.com/).

### 1. Clone the repository
```bash
git clone [https://github.com/your-username/netflix-movie-recommender.git](https://github.com/your-username/netflix-movie-recommender.git)
cd netflix-movie-recommender
