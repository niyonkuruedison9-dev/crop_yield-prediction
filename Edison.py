# -*- coding: utf-8 -*-
"""
Created on Thu Nov  6 23:19:35 2025

@author: user
"""

import streamlit as st
import pickle
import numpy as np

# Load Model
with open("crop_yield_model.pkl", "rb") as file:
    model = pickle.load(file)

# App Title
st.title("🌾 Crop Yield Prediction from Temperature")

# User Input
temperature = st.number_input("Enter Temperature (°C):", min_value=0.0, max_value=60.0, step=0.1)

# Predict Button
if st.button("Predict Crop Yield"):
    input_data = np.array([[temperature]])
    predicted_yield = model.predict(input_data)[0]
    st.success(f"🌱 Predicted Crop Yield: **{predicted_yield:.2f} tons/ha**")