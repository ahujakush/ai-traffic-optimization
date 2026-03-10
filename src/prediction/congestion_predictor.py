import joblib
import numpy as np

MODEL_PATH = "models/congestion_model.pkl"

# Load trained model once
model = joblib.load(MODEL_PATH)

def predict_density(vehicle_count):
    input_data = np.array([[vehicle_count]])
    prediction = model.predict(input_data)
    return prediction[0]
