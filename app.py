
import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(
    page_title="Online Course Recommendation System",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Online Course Recommendation System")

@st.cache_data
def load_data():
    courses = pd.read_csv("final_course_features.csv")
    matrix = pd.read_csv(
        "final_training_matrix.csv",
        index_col=0
    )
    matrix.index = matrix.index.astype(str)
    return courses, matrix

@st.cache_resource
def load_models():
    scaler = joblib.load("course_scaler.pkl")
    content_sim = joblib.load("content_similarity.pkl")
    collaborative_sim = joblib.load(
        "collaborative_similarity.pkl"
    )
    return scaler, content_sim, collaborative_sim

courses, matrix = load_data()
scaler, content_sim, collaborative_sim = load_models()

st.sidebar.header("Recommendation Settings")

option = st.sidebar.selectbox(
    "Choose Recommendation Type",
    ["Content-Based Filtering", "Collaborative Filtering"]
)

if option == "Content-Based Filtering":

    selected_course = st.selectbox(
        "Select Your Course",
        courses["course_name"].tolist()
    )

    if st.button("Recommend Courses"):

        scores = content_sim.loc[selected_course]

        recommendations = (
            scores.drop(selected_course)
            .sort_values(ascending=False)
            .head(5)
        )

        st.subheader("Recommended Courses")

        for course, score in recommendations.items():
            st.write(f"📘 {course}")
            st.write(f"Similarity Score: {score:.3f}")

else:

    user_id = st.selectbox(
        "Select User ID",
        matrix.index.tolist()
    )

    if st.button("Recommend Courses"):

        if user_id not in collaborative_sim.index:
            st.warning("User not found.")
        else:

            history = matrix.loc[user_id].dropna()

            if history.empty:
                st.warning("No course history found.")

            else:

                rating_weights = history - history.mean()

                scores = collaborative_sim[
                    history.index
                ].dot(rating_weights)

                denominator = collaborative_sim[
                    history.index
                ].abs().dot(
                    (rating_weights != 0).astype(int)
                )

                scores = scores / denominator.replace(
                    0, np.nan
                )

                scores = scores.drop(
                    index=history.index,
                    errors="ignore"
                ).dropna()

                recommendations = scores.sort_values(
                    ascending=False
                ).head(5)

                st.subheader("Recommended Courses")

                for course, score in recommendations.items():
                    st.write(f"📘 {course}")
                    st.write(f"Recommendation Score: {score:.3f}")
