import streamlit as st
from movie_recommendation_system import recommend

st.title("🎬 Movie Recommendation System")

movie = st.text_input("Enter Movie Name")

if st.button("Recommend"):
    movie = movie.strip()

    recommendations = recommend(movie)

    if recommendations:
        st.subheader("Recommended Movies")
        for m in recommendations:
            st.write("⭐", m)
    else:
        st.error("Movie not found!")