import streamlit as st
import pandas as pd
import joblib

st.title("🏠 House Price Prediction App")

# Load model
model = joblib.load("house_price_dataset.pkl")

st.write("Enter house details to predict price")

# User Inputs
area = st.number_input("Area (sqft)", min_value=500, max_value=10000, step=50)
bedrooms = st.number_input("Bedrooms", min_value=1, max_value=10, step=1)
bathrooms = st.number_input("Bathrooms", min_value=1, max_value=10, step=1)
age = st.number_input("Age of House (years)", min_value=0, max_value=100, step=1)

# Prediction button
if st.button("Predict Price"):

    input_data = pd.DataFrame({
        "area_sqft":[area],
        "bedrooms":[bedrooms],
        "bathrooms":[bathrooms],
        "age_years":[age]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted House Price: ₹ {prediction[0]:,.2f}")