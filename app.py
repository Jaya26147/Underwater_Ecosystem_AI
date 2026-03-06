import streamlit as st
import pickle
import pandas as pd

# Load saved model
with open("model/ecosystem_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("🌊 Underwater Ecosystem Collapse Predictor")
st.write("Enter ocean conditions below:")

# User inputs
temp = st.number_input("Temperature (°C)", 0.0, 50.0)
ph = st.number_input("pH Level", 6.0, 9.0)
oxygen = st.number_input("Dissolved Oxygen", 0.0, 15.0)
salinity = st.number_input("Salinity", 20.0, 50.0)
pollution = st.number_input("Pollution Index", 0.0, 100.0)
coral = st.number_input("Coral Cover Percentage", 0.0, 100.0)

# Automatic prediction (no button)
input_data = pd.DataFrame(
    [[temp, ph, oxygen, salinity, pollution, coral]],
    columns=[
        "Temperature",
        "pH",
        "Dissolved_Oxygen",
        "Salinity",
        "Pollution_Index",
        "Coral_Cover_Percentage"
    ]
)

prediction = model.predict(input_data)

if prediction[0] == 1:
    st.error("⚠ Ecosystem At Risk of Collapse!")
else:
    st.success("✅ Ecosystem is Stable!")