import streamlit as st
import numpy as np
import pickle

# Load model
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("🔐 Intrusion Detection System")

st.write("Enter network features to detect intrusion")

# Input
user_input = st.text_input("Enter values (comma separated):")

if st.button("Detect Threat"):
    try:
        data = list(map(float, user_input.split(",")))
        data = np.array(data).reshape(1, -1)

        scaled = scaler.transform(data)
        result = model.predict(scaled)[0]

        if result == 1:
            st.error("🚨 Attack Detected!")
        else:
            st.success("✅ Normal Traffic")

    except:
        st.warning("Please enter valid input!")