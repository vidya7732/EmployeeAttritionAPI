from fastapi import FastAPI, UploadFile, File
import pandas as pd
import pickle
import os
from io import BytesIO

app = FastAPI(title="Employee Attrition Prediction API")

# ✅ Model load करा
folder_path = r"C:\Users\vidya\EmployeeAttritionAPI"
pickle_file = os.path.join(folder_path, "Employee_Attrition_Model.pkl")

with open(pickle_file, "rb") as f:
    model = pickle.load(f)

@app.get("/")
def home():
    return {"message": "Employee Attrition API is running!"}

# ✅ Prediction route (dataset input)
@app.post("/predictfile/")
async def predict_file(file: UploadFile = File(...)):
    # CSV फाइल वाचा
    contents = await file.read()
    df = pd.read_csv(BytesIO(contents))

    # Model ने prediction करा
    predictions = model.predict(df)

    # Result DataFrame मध्ये जोडा
    df['Prediction'] = predictions

    # Output परत पाठवा
    return df.to_dict(orient="records")
