import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.set_page_config(page_title="Iris Classifier", page_icon="🌸")
st.title("🌸 Iris Species Classifier")
st.write("Enter the flower measurements (in centimetres) to predict the species.")

col1, col2 = st.columns(2)
with col1:
    sepal_length = st.number_input("Sepal length (cm)", 0.1, 10.0, 5.1, 0.1)
    petal_length = st.number_input("Petal length (cm)", 0.1, 10.0, 1.4, 0.1)
with col2:
    sepal_width = st.number_input("Sepal width (cm)", 0.1, 10.0, 3.5, 0.1)
    petal_width = st.number_input("Petal width (cm)", 0.1, 10.0, 0.2, 0.1)

if st.button("Predict", type="primary"):
    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }
    try:
        resp = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        resp.raise_for_status()
        st.success(f"Predicted species: **{resp.json()['species']}**")
    except requests.exceptions.RequestException as exc:
        st.error(f"Could not get a prediction from the API: {exc}")
