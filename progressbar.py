import streamlit as st
import requests
from datetime import date
import time
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------
# Backend API URL
# --------------------------------------
API_URL = "http://127.0.0.1:8000/predict"

# --------------------------------------
# Page Config
# --------------------------------------
st.set_page_config(page_title="Employee Attrition Prediction", page_icon="🧠", layout="centered")

# --------------------------------------
# Custom CSS (White & Professional Theme)
# --------------------------------------
st.markdown("""
<style>
.main {
    background-color: #f7f9fb;
    color: #222;
    font-family: 'Segoe UI', sans-serif;
}
.container {
    background-color: #ffffff;
    max-width: 750px;
    margin: auto;
    padding: 35px;
    border-radius: 15px;
    box-shadow: 0 4px 25px rgba(0,0,0,0.1);
}
h2 {
    color: #004aad;
    font-weight: 700;
    text-align: center;
    margin-bottom: 5px;
}
p.subtext {
    color: #666;
    text-align: center;
    font-size: 13px;
    margin-bottom: 20px;
}
label, p {
    color: #333 !important;
    font-size: 14px !important;
    font-weight: 500 !important;
}
.stTextInput>div>div>input, .stNumberInput>div>div>input, 
.stDateInput>div>div>input, textarea {
    background-color: #f0f4f8 !important;
    color: #222 !important;
    border-radius: 8px !important;
    border: 1px solid #cfd8e3 !important;
}
.stSelectbox>div>div {
    background-color: #f0f4f8 !important;
    border: none !important;
    box-shadow: none !important;
}
.stSelectbox>div>div>div {
    border-radius: 8px !important;
    border: 1px solid #cfd8e3 !important;
    background-color: #f0f4f8 !important;
    color: #222 !important;
}
.stSelectbox label {
    font-weight: 600 !important;
}
.stButton>button {
    background-color: #004aad;
    color: white;
    border-radius: 10px;
    width: 50%;
    font-size: 16px;
    font-weight: 600;
    transition: 0.3s;
    display: block;
    margin: 15px auto 0 auto;
}
.stButton>button:hover {
    background-color: #005ce6;
    transform: scale(1.03);
}
.alert-box {
    background-color: #ffe6e6;
    color: #cc0000;
    padding: 12px;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
    margin-top: 10px;
    border: 1px solid #ffb3b3;
}
.success-box {
    background-color: #e6ffef;
    color: #006633;
    padding: 12px;
    border-radius: 8px;
    text-align: center;
    font-weight: bold;
    margin-top: 10px;
    border: 1px solid #99e6b3;
}
.refresh-btn {
    background-color: #e0ebff;
    color: #004aad;
    border: 1px solid #aac4ff;
    border-radius: 8px;
    padding: 6px 15px;
    cursor: pointer;
    transition: 0.2s;
}
.refresh-btn:hover {
    background-color: #c7daff;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------
st.markdown("""
<div class="container">
    <h2>👩‍💼 Employee Attrition Prediction System</h2>
    <p class="subtext">Enter employee details below to predict whether they are likely to leave the company.</p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------
# Form Layout
# --------------------------------------
with st.form("attrition_form"):
    col1, col2 = st.columns(2)

    with col1:
        emp_id = st.number_input("Employee ID", min_value=1, value=101)
        emp_name = st.text_input("Employee Name", "John Doe")
        age = st.number_input("Age", min_value=18, max_value=60, value=25)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        department = st.selectbox("Department", ["Sales", "HR", "Finance", "IT", "Marketing"])
        education = st.selectbox("Education Level", ["High School", "Bachelor", "Master", "PhD"])

    with col2:
        salary = st.number_input("Monthly Salary", min_value=10000, max_value=200000, value=50000)
        year = st.number_input("Year", min_value=2000, max_value=2030, value=2024)
        rating = st.slider("Rating (1–10)", 1, 10, 5)
        projects = st.number_input("Projects Completed", min_value=0, max_value=50, value=3)
        promotion = st.selectbox("Promotion in Last Year?", ["Yes", "No"])
        feedback_date = st.date_input("Feedback Date", value=date.today())
        satisfaction = st.slider("Satisfaction Score (1–10)", 1, 10, 5)

    comments = st.text_area("Comments", "Hard-working and punctual")

    submit = st.form_submit_button("🔍 Predict Attrition")

# --------------------------------------
# Prediction Logic
# --------------------------------------
if submit:
    progress = st.progress(0)
    for i in range(60):
        time.sleep(0.015)
        progress.progress(i + 1)

    sentiment_value = 0.5

    input_data = {
        "Age": age,
        "Salary": salary,
        "Rating": rating,
        "ProjectsCompleted": projects,
        "SatisfactionScore": satisfaction,
        "Sentiment": sentiment_value
    }

    try:
        response = requests.post(API_URL, json=input_data)
        progress.progress(80)

        if response.status_code == 200:
            result = response.json()
            prediction = result.get("prediction")

            st.markdown(f"**👤 Employee Name:** {emp_name} (ID: {emp_id})")

            if str(prediction).lower() in ["yes", "1", "true", "leave"]:
                st.markdown("<div class='alert-box'>⚠️ Employee is likely to leave the company.</div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='success-box'>✅ Employee is likely to stay in the company.</div>", unsafe_allow_html=True)

            progress.progress(100)

            # Charts Section
            st.markdown("### 📊 Employee Performance Summary")
            df = pd.DataFrame({
                'Metric': ['Rating', 'Projects', 'Satisfaction'],
                'Value': [rating, projects, satisfaction]
            })

            # Bar Chart
            fig, ax = plt.subplots()
            ax.bar(df['Metric'], df['Value'])
            ax.set_ylabel('Score')
            ax.set_title('Performance Overview')
            st.pyplot(fig)

            # Pie Chart
            st.markdown("#### 📈 Performance Distribution")
            fig2, ax2 = plt.subplots()
            ax2.pie(df['Value'], labels=df['Metric'], autopct='%1.1f%%', startangle=90)
            ax2.axis('equal')
            st.pyplot(fig2)

        else:
            st.error("❌ Error: Could not get response from API. Please check backend.")
            progress.empty()

    except Exception as e:
        st.error(f"⚠️ API Connection Error: {e}")
        progress.empty()
