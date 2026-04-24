import streamlit as st # type: ignore[import]
import requests # type: ignore[import]
import pandas as pd # type: ignore[import]

API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(
    page_title="EV Battery Health Analytics",
    page_icon="🔋",
    layout="wide"
)

st.markdown("""
<style>
.main-header {
    background: linear-gradient(90deg, #0f172a, #1e3a8a);
    padding: 28px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.metric-card {
    background-color: #f8fafc;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #e2e8f0;
}
.section-card {
    background-color: #ffffff;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #e5e7eb;
    margin-bottom: 18px;
}
.small-text {
    color: #64748b;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

div.stButton > button:first-child {
    background-color: #2D2D73;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
    height: 3rem;
}

div.stButton > button:first-child:hover {
    background-color: #1D1D4A;
    color: white;
}

div.stButton > button:first-child:active {
    background-color: #991b1b;
    color: white;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>EV Battery Health Analytics</h1>
    <p>Check your EV battery health instantly using driving, charging, and temperature data. Get an estimated SOH score, risk level, and simple maintenance tips to improve battery life.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:

    st.divider()

    st.markdown("✔️ Quick Reference")
    st.write("SOH ≥ 85% → Good")
    st.write("70–84% → Moderate")
    st.write("< 70% → Poor")

    st.divider()

tab1, tab2, tab3 = st.tabs(
    ["🔋 Battery Profile", "📈 Operating Conditions", "⚡ Charging Behaviour"]
)

with tab1:
    st.subheader("Battery & Vehicle Profile")

    col1, col2, col3 = st.columns(3)

    with col1:
        vehicle_model = st.selectbox(
            "Vehicle Model",
            ["BMW i3", "Tesla Model 3", "Nissan Leaf", "Hyundai Kona EV", "VW ID.4"]
        )

    with col2:
        battery_chemistry = st.selectbox(
            "Battery Chemistry",
            ["NMC", "LFP", "NCA"]
        )

    with col3:
        battery_age_years = st.slider(
            "Battery Age (Years)",
            0.0, 20.0, 4.0, 0.5
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        mileage_km = st.number_input(
            "Mileage (km)",
            min_value=0.0,
            max_value=300000.0,
            value=75000.0,
            step=1000.0
        )

    with col5:
        range_km = st.slider(
            "Estimated Range (km)",
            50.0, 700.0, 310.0, 5.0
        )

    with col6:
        energy_consumption_kwh_per_100km = st.slider(
            "Energy Consumption (kWh / 100 km)",
            8.0, 35.0, 17.5, 0.1
        )

with tab2:
    st.subheader("Thermal & Electrical Conditions")

    col1, col2, col3 = st.columns(3)

    with col1:
        avg_temperature_c = st.slider(
            "Average Temperature (°C)",
            -20.0, 70.0, 32.0, 0.5
        )

    with col2:
        max_temperature_c = st.slider(
            "Maximum Temperature (°C)",
            -20.0, 90.0, 42.0, 0.5
        )

    with col3:
        min_temperature_c = st.slider(
            "Minimum Temperature (°C)",
            -30.0, 60.0, 18.0, 0.5
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        pack_voltage_v = st.number_input(
            "Pack Voltage (V)",
            100.0, 900.0, 360.0, 1.0
        )

    with col5:
        avg_current_a = st.number_input(
            "Average Current (A)",
            0.0, 500.0, 85.0, 1.0
        )

    with col6:
        internal_resistance_mohm = st.number_input(
            "Internal Resistance (mΩ)",
            1.0, 100.0, 24.0, 0.5
        )

with tab3:
    st.subheader("Charging Usage Pattern")

    col1, col2, col3 = st.columns(3)

    with col1:
        charge_cycles = st.number_input(
            "Charge Cycles",
            0, 3000, 650, 10
        )

    with col2:
        total_charges = st.number_input(
            "Total Charges",
            0, 5000, 900, 10
        )

    with col3:
        fast_charge_count = st.number_input(
            "Fast Charge Count",
            0, 3000, 250, 10
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        fast_charge_ratio = st.slider(
            "Fast Charge Ratio",
            0.0, 1.0, 0.28, 0.01
        )

    with col5:
        avg_soc_percent = st.slider(
            "Average SOC (%)",
            0.0, 100.0, 72.0, 1.0
        )

    with col6:
        avg_depth_of_discharge_percent = st.slider(
            "Average Depth of Discharge (%)",
            0.0, 100.0, 58.0, 1.0
        )

    col7, col8 = st.columns(2)

    with col7:
        charging_duration_avg_min = st.number_input(
            "Avg Charging Duration (min)",
            1.0, 1000.0, 145.0, 5.0
        )

    with col8:
        discharging_duration_avg_min = st.number_input(
            "Avg Discharging Duration (min)",
            1.0, 2000.0, 310.0, 5.0
        )


st.divider()

analyze = st.button("Analyze Battery Health", use_container_width=True)


if analyze:
 with st.spinner("Analyzing battery health... Please wait"):
    input_payload = {
        "vehicle_model": vehicle_model,
        "battery_chemistry": battery_chemistry,
        "battery_age_years": battery_age_years,
        "mileage_km": mileage_km,
        "charge_cycles": charge_cycles,
        "total_charges": total_charges,
        "fast_charge_count": fast_charge_count,
        "fast_charge_ratio": fast_charge_ratio,
        "avg_temperature_c": avg_temperature_c,
        "max_temperature_c": max_temperature_c,
        "min_temperature_c": min_temperature_c,
        "avg_soc_percent": avg_soc_percent,
        "avg_depth_of_discharge_percent": avg_depth_of_discharge_percent,
        "pack_voltage_v": pack_voltage_v,
        "avg_current_a": avg_current_a,
        "internal_resistance_mohm": internal_resistance_mohm,
        "charging_duration_avg_min": charging_duration_avg_min,
        "discharging_duration_avg_min": discharging_duration_avg_min,
        "energy_consumption_kwh_per_100km": energy_consumption_kwh_per_100km,
        "range_km": range_km
    }

    try:
        response = requests.post(API_URL, json=input_payload)

        if response.status_code == 200:
            result = response.json()

            prediction = result["prediction"]
            recommendations = result["recommendations"]

            st.success("Battery analysis completed successfully ✅")

            st.subheader("Prediction Summary")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric("Predicted SOH", f"{prediction['predicted_soh_percent']}%")

            with col2:
                st.metric("Health Status", prediction["battery_health_status"])

            with col3:
                st.metric("Risk Level", prediction["risk_level"])

            with col4:
                st.metric("Estimated Range", f"{range_km} km")

            soh_value = prediction["predicted_soh_percent"]

            st.progress(int(soh_value))

            if soh_value >= 85:
                st.success("🟢 Battery is in good condition.")
            elif soh_value >= 70:
                st.warning("🟡 Battery shows moderate degradation.")
            else:
                st.error("🔴 Battery health is poor and needs inspection.")

            st.divider()

            left, right = st.columns([1.2, 1])

            with left:
                st.subheader("⚙️ Maintenance Recommendations")

                for rec in recommendations:
                    st.info(rec)

            with right:
                st.subheader("Battery Input Summary")

                summary_df = pd.DataFrame(
                    input_payload.items(),
                    columns=["Parameter", "Value"]
                )

                st.dataframe(summary_df, use_container_width=True)

        else:
            st.error("Backend returned an error.")
            st.write(response.text)

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to FastAPI backend.")
        st.info("Start backend first: `uvicorn app.main:app --reload`")