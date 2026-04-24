from fastapi import FastAPI, HTTPException # type: ignore[import]
from pydantic import BaseModel # type: ignore[import]
from app.prediction import predict_soh
from app.recommendation import generate_recommendations

app = FastAPI(
    title="EV Battery Health Prediction API",
    description="Predicts EV battery State of Health using ML model",
    version="1.0.0"
)

class BatteryInput(BaseModel):
    vehicle_model: str
    battery_chemistry: str
    battery_age_years: float
    mileage_km: float
    charge_cycles: int
    total_charges: int
    fast_charge_count: int
    fast_charge_ratio: float
    avg_temperature_c: float
    max_temperature_c: float
    min_temperature_c: float
    avg_soc_percent: float
    avg_depth_of_discharge_percent: float
    pack_voltage_v: float
    avg_current_a: float
    internal_resistance_mohm: float
    charging_duration_avg_min: float
    discharging_duration_avg_min: float
    energy_consumption_kwh_per_100km: float
    range_km: float

@app.get("/")
def home():
    return {
        "message": "EV Battery Health Prediction API is running successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.post("/predict")
def predict_battery_health(input_data: BatteryInput):
    try:
        input_dict = input_data.model_dump()

        prediction_result = predict_soh(input_dict)
        recommendations = generate_recommendations(
            input_dict,
            prediction_result
        )

        return {
            "input_summary": input_dict,
            "prediction": prediction_result,
            "recommendations": recommendations
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))