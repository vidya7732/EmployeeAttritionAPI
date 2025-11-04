from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import pickle
import os

# -------------------------------
# 1️⃣ FastAPI App Initialization
# -------------------------------
app = FastAPI(title="Employee Attrition Prediction API")

# -------------------------------
# 2️⃣ Load Pickle Model
# -------------------------------
folder_path = r"C:\Users\vidya\EmployeeAttritionAPI"
pickle_file = os.path.join(folder_path, "Employee_Attrition_Model.pkl")

# ✅ Model load करताना typing error 'a' काढला आहे
with open(pickle_file, "rb") as file:
    loaded_model = pickle.load(file)

print("✅ Model loaded successfully!")

# -------------------------------
# 3️⃣ Input Data Schema using Pydantic
# -------------------------------
class EmployeeData(BaseModel):
    Age: int
    Salary: float
    Rating: int
    ProjectsCompleted: int
    SatisfactionScore: int
    Sentiment: float

# -------------------------------
# 4️⃣ Home Route
# -------------------------------
@app.get("/")
def home():
    return {"message": "Employee Attrition Prediction API is running!"}

# -------------------------------
# 5️⃣ Prediction Route with Threshold Logic
# -------------------------------
@app.post("/predict/")
def predict_attrition(employee: EmployeeData):

    # 🧩 Step 1: Convert input data into DataFrame
    input_data = pd.DataFrame([{
        "Age": employee.Age,
        "Salary": employee.Salary,
        "Rating": employee.Rating,
        "ProjectsCompleted": employee.ProjectsCompleted,
        "SatisfactionScore": employee.SatisfactionScore,
        "Sentiment": employee.Sentiment
    }])

    # 🧠 Step 2: Predict probabilities
    probabilities = loaded_model.predict_proba(input_data)[0]

    # 🔍 Step 3: Custom Threshold Logic
    # -----------------------------------------------------
    # 👉 Normally model takes 0.5 as cutoff (>=0.5 → Leave)
    # 👉 But we lower it to 0.4 for better sensitivity
    # -----------------------------------------------------
    leave_probability = probabilities[1]  # index [1] = Leave class
    stay_probability = probabilities[0]   # index [0] = Stay class

    # ✅ If Leave probability > 0.4, classify as Leave
    threshold = 0.4
    if leave_probability > threshold:
        result = "Yes (Leave)"
    else:
        result = "No (Stay)"

    # 🧾 Step 4: Return structured JSON response
    return {
        "Attrition_Prediction": result,
        "Threshold_Used": threshold,
        "Probabilities": {
            "Stay": round(float(stay_probability), 3),
            "Leave": round(float(leave_probability), 3)
        }
    }
