import streamlit as st
import pandas as pd
import requests

st.title("📊 Employee Attrition Prediction App")

# API URL
api_url = "http://127.0.0.1:8000/predictfile/"

# ✅ File upload section
uploaded_file = st.file_uploader("Upload your employee dataset (CSV format)", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("### Uploaded Data:")
    st.dataframe(df)

    # Predict button
    if st.button("Predict Attrition"):
        files = {"file": uploaded_file.getvalue()}
        response = requests.post(api_url, files=files)

        if response.status_code == 200:
            result = response.json()
            result_df = pd.DataFrame(result)
            st.write("### Prediction Results:")
            st.dataframe(result_df)
        else:
            st.error("⚠️ API request failed. Please make sure FastAPI is running.")
