def generate_recommendations(input_data: dict, prediction_result: dict) -> list:

    recommendations = []

    soh = prediction_result["predicted_soh_percent"]

    if soh >= 85:
        recommendations.append(
            "Battery health is good. Continue normal charging and maintenance practices."
        )
    elif soh >= 70:
        recommendations.append(
            "Battery health is moderate. Monitor battery performance and plan inspection during the next service."
        )
    else:
        recommendations.append(
            "Battery health is poor. Schedule a detailed battery inspection as soon as possible."
        )

    if input_data["avg_temperature_c"] > 38 or input_data["max_temperature_c"] > 45:
        recommendations.append(
            "Battery temperature is high. Avoid fast charging in hot conditions and park in shaded areas when possible."
        )

    if input_data["fast_charge_ratio"] > 0.35:
        recommendations.append(
            "Fast charging usage is high. Reduce frequent DC fast charging to slow battery degradation."
        )

    if input_data["charge_cycles"] > 800:
        recommendations.append(
            "Charge cycle count is high. Monitor range drop and charging behavior regularly."
        )

    if input_data["internal_resistance_mohm"] > 30:
        recommendations.append(
            "Internal resistance is elevated. Battery efficiency may be reduced; professional inspection is recommended."
        )

    if input_data["avg_depth_of_discharge_percent"] > 70:
        recommendations.append(
            "Depth of discharge is high. Avoid regularly draining the battery too low before charging."
        )

    if input_data["avg_soc_percent"] > 90:
        recommendations.append(
            "Average SOC is very high. Avoid keeping the battery near 100% for long periods."
        )

    if input_data["range_km"] < 180:
        recommendations.append(
            "Estimated driving range is low. Check battery capacity and energy consumption trends."
        )

    if not recommendations:
        recommendations.append(
            "No major battery stress indicators found. Continue regular monitoring."
        )

    return recommendations