import streamlit as st
import pandas as pd
import joblib

# Load the trained model and its expected columns
model = joblib.load("house_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.title("House Price Predictor")
st.write("Estimate a house's sale price from a few key features.")


overall_qual = st.slider("Overall Quality (1-10)", 1, 10, 5)
gr_liv_area = st.number_input("Living Area (sq ft)", 500, 5000, 1500)
garage_cars = st.slider("Garage Capacity (cars)", 0, 4, 2)
total_bsmt_sf = st.number_input("Total Basement Area (sq ft)", 0, 3000, 800)
year_built = st.number_input("Year Built", 1870, 2026, 2000)

if st.button("Predict Price"):
    # Build a row matching the model's expected columns, filled with 0 by default
    input_row = pd.DataFrame([[0] * len(model_columns)], columns=model_columns)

    for col, val in {
        "OverallQual": overall_qual,
        "GrLivArea": gr_liv_area,
        "GarageCars": garage_cars,
        "TotalBsmtSF": total_bsmt_sf,
        "YearBuilt": year_built,
    }.items():
        if col in input_row.columns:
            input_row[col] = val

    price = model.predict(input_row)[0]
    st.success(f"Estimated Price: ${price:,.0f}")