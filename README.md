# 📚 Online Course Recommendation System

## 📌 Project Overview

The **Online Course Recommendation System** is a Data Science and Machine Learning project designed to recommend relevant online courses to users based on course characteristics, user preferences, and previous learning interactions.

The system uses recommendation techniques to help learners discover suitable courses based on their interests and learning history.

It implements Content-Based Filtering, Collaborative Filtering, and Hybrid Recommendation approaches to generate personalized course recommendations.

## 🎯 Project Objectives

- Recommend relevant online courses to users.
- Analyze course ratings, prices, difficulty levels, and durations.
- Understand user learning behavior and preferences.
- Build personalized course recommendations.
- Compare different recommendation techniques.
- Develop an interactive web application using Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

## 📂 Dataset Description

The dataset contains 100,000 records and 14 features, including:

- User ID
- Course ID
- Course Name
- Instructor
- Course Duration
- Certification Availability
- Difficulty Level
- Course Rating
- Enrollment Numbers
- Course Price
- Feedback Score
- Study Material Availability
- Time Spent
- Previous Courses Taken

## 🔍 Project Workflow

### 1. Data Cleaning
- Handled missing values.
- Checked duplicate records.
- Inspected data types.
- Checked data consistency.

### 2. Exploratory Data Analysis (EDA)
- Univariate Analysis
- Bivariate Analysis
- Course-wise Analysis
- Correlation Analysis
- Outlier Detection
- Data Visualization

### 3. Feature Engineering
- Categorical Encoding
- Feature Scaling
- Course Feature Extraction
- User-Course Interaction Preparation
- User-Item Matrix Creation

### 4. Recommendation System Development

**Content-Based Filtering:** Recommends similar courses based on course characteristics.

**Collaborative Filtering:** Uses user-course rating patterns to generate recommendations.

**Hybrid Recommendation:** Combines content-based and collaborative recommendation scores.

### 5. Model Evaluation
- Precision@K
- Recall@K
- Hit Rate@K
- Recommendation Model Comparison

### 6. Deployment
Developed an interactive Streamlit application to allow users to explore courses and receive recommendations.

## 📁 Project Structure

```text
Online-Course-Recommendation/
│
├── app.py
├── requirements.txt
├── online_course_cleaned.xlsx
│
├── final_course_features.csv
├── final_training_matrix.csv
│
├── course_scaler.pkl
├── content_similarity.pkl
├── collaborative_similarity.pkl
│
├── model_evaluation_results.csv
│
└── README.md
```

## 🚀 How to Run the Project

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Online-Course-Recommendation
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

## 💡 Key Features

- Course similarity recommendations.
- Personalized course suggestions.
- Multiple recommendation techniques.
- Course rating and feature analysis.
- Interactive Streamlit interface.

## 🔮 Future Improvements

- Add more courses and user interaction data.
- Improve recommendation accuracy.
- Implement advanced recommendation algorithms.
- Add user registration and login.
- Include course search and filtering.
- Improve the user interface.
- Integrate real-time course information.

## 👩‍💻 Author

**Aditi Sawant**

B.Tech – Computer Science and Engineering

GitHub: https://github.com/Aditis0928

---

⭐ If you find this project interesting, consider giving the repository a star!
