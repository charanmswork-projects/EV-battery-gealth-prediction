# EV Battery Health Prediction Dashboard

A Machine Learning based dashboard that predicts EV battery **State of Health (SOH)** using battery usage, charging behavior, temperature, and vehicle data.

## Features

- Predict battery SOH %
- Health status: Good / Moderate / Poor
- Risk level detection
- Maintenance recommendations
- Interactive Streamlit dashboard
- FastAPI backend integration

## Tech Stack

- Python
- Streamlit
- FastAPI
- Scikit-learn
- Random Forest Regressor
- Pandas / NumPy

## Run Project

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
streamlit run frontend/streamlit_app.py