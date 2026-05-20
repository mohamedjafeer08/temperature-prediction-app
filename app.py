import streamlit as st
import pandas as pd
import joblib
from datetime import datetime

# Load trained model
model = joblib.load("temperature_prediction_model.pkl")

st.set_page_config(
    page_title="Temperature Prediction App",
    page_icon="🌡️",
    layout="centered"
)

st.title("🌡️ Temperature Prediction App")
st.write("Enter weather details to predict temperature")

# Inputs
humidity = st.slider("Humidity (%)", 0, 100, 50)
wind_speed = st.number_input("Wind Speed", min_value=0.0, value=10.0)
pressure = st.number_input("Pressure", min_value=900.0, value=1013.0)

selected_date = st.date_input("Select Date")

# Extract date features
month = selected_date.month
day = selected_date.day
day_of_week = selected_date.weekday()

if st.button("Predict Temperature"):
    input_data = pd.DataFrame([[
        humidity,
        wind_speed,
        pressure,
        month,
        day,
        day_of_week
    ]], columns=[
        'Humidity',
        'WindSpeed',
        'Pressure',
        'Month',
        'Day',
        'DayOfWeek'
    ])

    prediction = model.predict(input_data)

    st.success(f"Predicted Temperature: {prediction[0]:.2f} °C")