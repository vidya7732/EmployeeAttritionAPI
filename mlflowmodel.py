import pickle
import mlflow
import mlflow.sklearn
import pandas as pd

# Load pickle model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Function to log model to MLflow
def log_model_to_mlflow():
    mlflow.set_experiment("Employee_Attrition_Experiment")
    with mlflow.start_run():
        # Log model
        mlflow.sklearn.log_model(model, "random_forest_model")
        print("Model logged to MLflow")

# Function to predict
def predict_attrition(data: dict):
    df = pd.DataFrame([data])
    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]  # probability of attrition
    return {"Attrition": int(pred), "Probability": float(prob)}
