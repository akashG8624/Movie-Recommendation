import streamlit as st
import pickle
import pandas as pd
import requests

def fetch_poster_details(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=62b7a6f49f881b5240cb14fd698467fe&language=en-US"
    response = requests.get(url.format(movie_id=movie_id))
    if response.status_code == 200:
        data = response.json()
        poster_path = data.get("poster_path")
        overview = data.get("overview", "No description available.")
        if poster_path:
            poster_url = "https://image.tmdb.org/t/p/w500/" + poster_path
            return poster_url, overview
    return None, "Overview not available."

def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    recommended_movies_posters = []
    recommended_movies_overviews = []

    for i in movie_list:
        movie_id = movies.iloc[i[0]].id
        recommended_movies.append(movies.iloc[i[0]].title)
        poster, overview = fetch_poster_details(movie_id)
        recommended_movies_posters.append(poster)
        recommended_movies_overviews.append(overview)
       

    return recommended_movies, recommended_movies_posters, recommended_movies_overviews

# Load pre-trained data
movie_dict = pickle.load(open('movies.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

st.set_page_config(layout="wide")
st.title('🎥 Movie Recommendation System')

selected_movie_name = st.selectbox(
    'Pick a movie to get recommendations:',
    movies['title'].values
)

if st.button('Recommend'):
    with st.spinner('Fetching movies you might love...'):
        names, posters, overviews = recommend(selected_movie_name)

    cols = st.columns(5)
    for idx, col in enumerate(cols):
        with col:
            st.subheader(names[idx])
            if posters[idx]:
                st.image(posters[idx])
            else:
                st.text("Poster not available.")
            st.caption(overviews[idx])
             
