import streamlit as st
import joblib
import pandas as pd

model = joblib.load("house_price_model.pkl")

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction System")
st.write("Predict house price based on house age, bedrooms, and land area.")

st.divider()

house_age = st.number_input(
    "House Age",
    min_value=0,
    max_value=100,
    value=5
)

bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=20,
    value=3
)

acres = st.number_input(
    "Land Area in Acres",
    min_value=0.01,
    max_value=10.0,
    value=0.10,
    step=0.01
)

if st.button("Predict House Price"):
    input_data = pd.DataFrame({
        "HouseAge": [house_age],
        "Bedrooms": [bedrooms],
        "Acres": [acres]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted House Price: ₹ {prediction[0]:,.0f}")

st.divider()

