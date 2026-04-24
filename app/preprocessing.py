import pandas as pd # type: ignore[import]

def create_input_dataframe(input_data: dict) -> pd.DataFrame:

    df = pd.DataFrame([input_data])
    return df

def validate_battery_input(input_data: dict) -> dict:

    required_fields = [
        "vehicle_model",
        "battery_chemistry",
        "battery_age_years",
        "mileage_km",
        "charge_cycles",
        "total_charges",
        "fast_charge_count",
        "fast_charge_ratio",
        "avg_temperature_c",
        "max_temperature_c",
        "min_temperature_c",
        "avg_soc_percent",
        "avg_depth_of_discharge_percent",
        "pack_voltage_v",
        "avg_current_a",
        "internal_resistance_mohm",
        "charging_duration_avg_min",
        "discharging_duration_avg_min",
        "energy_consumption_kwh_per_100km",
        "range_km"
    ]

    missing_fields = []

    for field in required_fields:
        if field not in input_data:
            missing_fields.append(field)

    if missing_fields:
        raise ValueError(f"Missing required fields: {missing_fields}")

    if input_data["battery_age_years"] < 0:
        raise ValueError("Battery age cannot be negative.")

    if input_data["mileage_km"] < 0:
        raise ValueError("Mileage cannot be negative.")

    if input_data["charge_cycles"] < 0:
        raise ValueError("Charge cycles cannot be negative.")

    if input_data["total_charges"] < 0:
        raise ValueError("Total charges cannot be negative.")

    if input_data["fast_charge_count"] < 0:
        raise ValueError("Fast charge count cannot be negative.")

    if not 0 <= input_data["fast_charge_ratio"] <= 1:
        raise ValueError("Fast charge ratio must be between 0 and 1.")

    if not 0 <= input_data["avg_soc_percent"] <= 100:
        raise ValueError("Average SOC must be between 0 and 100.")

    if not 0 <= input_data["avg_depth_of_discharge_percent"] <= 100:
        raise ValueError("Depth of discharge must be between 0 and 100.")

    if input_data["pack_voltage_v"] <= 0:
        raise ValueError("Pack voltage must be greater than 0.")

    if input_data["internal_resistance_mohm"] <= 0:
        raise ValueError("Internal resistance must be greater than 0.")

    return input_data


def preprocess_input(input_data: dict) -> pd.DataFrame:

    validated_data = validate_battery_input(input_data)
    input_df = create_input_dataframe(validated_data)

    return input_df