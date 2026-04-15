import pickle
import streamlit as st

import time

import requests
import os


def download_similarity():
    url = "https://drive.google.com/uc?id=1oM8nmC4B60wSF7xO63LpZMKKWS9xnrqS"

    response = requests.get(url)

    with open("similarity.pkl", "wb") as f:
        f.write(response.content)


def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=05c8e6330b1a7eecdb66b3fa429c6857&language=en-US"

        headers = {
            "User-Agent": "Mozilla/5.0"
        }

        response = requests.get(url, headers=headers, timeout=5)

        if response.status_code != 200:
            print("Status Error:", response.status_code)
            return "https://via.placeholder.com/500x750?text=No+Image"

        data = response.json()

        if data.get('poster_path') is None:
            return "https://via.placeholder.com/500x750?text=No+Image"

        # ⏳ important: avoid rate limit
        time.sleep(0.5)

        return "https://image.tmdb.org/t/p/w500/" + data['poster_path']

    except Exception as e:
        print("Error:", e)
        return "https://via.placeholder.com/500x750?text=Error"

def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names,recommended_movie_posters


st.header('Movie Recommender System')
movies = pickle.load(open('movies.pkl','rb'))
if not os.path.exists("similarity.pkl"):
    download_similarity()

similarity = pickle.load(open('similarity.pkl','rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])




