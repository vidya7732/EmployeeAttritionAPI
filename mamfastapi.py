from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import pickle
import uvicorn

# -----------------------------
# 1️⃣ FastAPI App
# -----------------------------
app = FastAPI(title="Employee Attrition Prediction API")

# -----------------------------
# 2️⃣ Input Data Model
# -----------------------------
class InputData(BaseModel):
    Age: int
    Salary: float
    Rating: int
    ProjectsCompleted: int
    SatisfactionScore: float
    Sentiment: float  
# -----------------------------
# 3️⃣ Load Pickle Model
# -----------------------------
model = pickle.load(open("Employee_Attrition_Model.pkl", "rb"))

# -----------------------------
# 4️⃣ Prediction Route
# -----------------------------
@app.post("/predict")
def predict(data: InputData):
    input_array = np.array([[
        data.Age,
        data.Salary,
        data.Rating,
        data.ProjectsCompleted,
        data.SatisfactionScore,
        data.Sentiment
    ]])
    
    prediction = model.predict(input_array)[0]
    return {"prediction": str(prediction)}

# -----------------------------
if __name__ == "__main__":
    uvicorn.run("mamfastapi:app", host="127.0.0.1", port=8000, reload=True)
