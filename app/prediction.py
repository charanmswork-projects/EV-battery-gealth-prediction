import os
import joblib # type: ignore[import]

from app.preprocessing import preprocess_input

MODEL_PATH = os.path.join("models", "battery_soh_model.pkl")

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"Model file not found at {MODEL_PATH}. "
            "Please train the model first using notebooks/model_training.ipynb"
        )

    model = joblib.load(MODEL_PATH)
    return model

def predict_soh(input_data: dict) -> dict:

    model = load_model()

    processed_input = preprocess_input(input_data)

    predicted_soh = model.predict(processed_input)[0]

    predicted_soh = round(float(predicted_soh), 2)

    if predicted_soh >= 85:
        health_status = "Good"
        risk_level = "Low"
    elif predicted_soh >= 70:
        health_status = "Moderate"
        risk_level = "Medium"
    else:
        health_status = "Poor"
        risk_level = "High"

    return {
        "predicted_soh_percent": predicted_soh,
        "battery_health_status": health_status,
        "risk_level": risk_level
    }