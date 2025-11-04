import streamlit as st
import requests
import pandas as pd

# -------------------------------
# 1️⃣ Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Employee Attrition Prediction Dashboard",
    page_icon="📊",
    layout="centered"
)

# -------------------------------
# 🎯 Title and Description
# -------------------------------
st.markdown(
    """
    <h1 style='text-align: center; color: #2F80ED;'>📊 Employee Attrition Prediction Dashboard</h1>
    <p style='text-align: center; color: #4F4F4F; font-size:18px;'>
        Enter employee details below to predict whether the employee will <b>Stay</b> or <b>Leave</b> the organization.
    </p>
    """,
    unsafe_allow_html=True
)

# -------------------------------
# 2️⃣ Input Section
# -------------------------------
st.markdown("### 🔹 Enter Employee Details")

# Create columns for neat alignment

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("🧍 Age", min_value=18, max_value=60, value=30)
    rating = st.slider("⭐ Performance Rating", 1, 5, 3)
    satisfaction = st.slider("😊 Satisfaction Score", 0, 10, 5)

with col2:
    salary = st.number_input("💰 Salary", min_value=10000, max_value=200000, value=10000)
    projects = st.number_input("📚 Projects Completed", min_value=0, max_value=20, value=5)
    sentiment = st.slider("💬 Sentiment Score", 0, 10, 5)

# -------------------------------
# 3️⃣ API Call Function
# -------------------------------
def get_prediction(age, salary, rating, projects, satisfaction, sentiment):
    url = "http://127.0.0.1:8000/predict/"  # FastAPI endpoint
    data = {
        "Age": age,
        "Salary": salary,
        "Rating": rating,
        "ProjectsCompleted": projects,
        "SatisfactionScore": satisfaction,
        "Sentiment": sentiment
    }

    try:
        response = requests.post(url, json=data)
        response.raise_for_status()  # Check for request errors
        return response.json()
    except Exception as e:
        st.error(f"⚠️ API Error: {e}")
        return None

# -------------------------------
# 4️⃣ Prediction Button
# -------------------------------
st.markdown("---")
st.markdown("### 🔮 Predict Employee Attrition")

if st.button("🚀 Predict Now"):
    with st.spinner("Model is predicting..."):
        result = get_prediction(age, salary, rating, projects, satisfaction, sentiment)

    if result:
        # -------------------------------
        # 5️⃣ Display Result
        # -------------------------------
        st.markdown("## 📈 Prediction Result")

        attrition = result.get("Attrition_Prediction", "N/A")
        probabilities = result.get("Probabilities", {})

        col1, col2 = st.columns(2)
        with col1:
            st.metric(label="🧠 Attrition Prediction", value=attrition)
        #with col2:
           # st.write("**Prediction Probabilities:**")
           # st.json(probabilities)

        # Add a visual probability bar
        stay_prob = probabilities.get("Stay", 0)
        leave_prob = probabilities.get("Leave", 0)

        st.progress(stay_prob)
        st.text(f"Stay Probability: {stay_prob*100:.2f}%")
        st.progress(leave_prob)
        st.text(f"Leave Probability: {leave_prob*100:.2f}%")

        if attrition.lower().startswith("no"):
            st.success("✅ Employee is likely to STAY with the company!")
        else:
            st.error("⚠️ Employee is likely to LEAVE the company!")

# -------------------------------
# 6️⃣ Footer
# -------------------------------
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
        <b>Developed by Vidya Munje 💻 | Powered by FastAPI ⚡ & Streamlit 🚀</b>
    </div>
    """,
    unsafe_allow_html=True
)
