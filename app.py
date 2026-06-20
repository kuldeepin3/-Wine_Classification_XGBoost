import streamlit as st
import pickle
import pandas as pd

# Load model
model = pickle.load(open("xgb_model.pkl", "rb"))

st.set_page_config(
    page_title="Wine Classification",
    page_icon="🍷",
    layout="centered"
)

st.title("🍷 Wine Class Prediction")
st.write("Predict the type of wine using chemical properties.")

alcohol = st.number_input("Alcohol", value=13.0)
malic_acid = st.number_input("Malic Acid", value=2.0)
ash = st.number_input("Ash", value=2.3)
alcalinity = st.number_input("Alcalinity of Ash", value=19.0)
magnesium = st.number_input("Magnesium", value=100.0)
phenols = st.number_input("Total Phenols", value=2.5)
flavanoids = st.number_input("Flavanoids", value=2.5)
nonflavanoid = st.number_input("Nonflavanoid Phenols", value=0.3)
proanthocyanins = st.number_input("Proanthocyanins", value=1.8)
color_intensity = st.number_input("Color Intensity", value=5.0)
hue = st.number_input("Hue", value=1.0)
od280 = st.number_input("OD280/OD315", value=3.0)
proline = st.number_input("Proline", value=750.0)


if st.button("Predict Wine Class"):

    input_df = pd.DataFrame({

        'alcohol':[alcohol],
        'malic_acid':[malic_acid],
        'ash':[ash],
        'alcalinity_of_ash':[alcalinity],
        'magnesium':[magnesium],
        'total_phenols':[phenols],
        'flavanoids':[flavanoids],
        'nonflavanoid_phenols':[nonflavanoid],
        'proanthocyanins':[proanthocyanins],
        'color_intensity':[color_intensity],
        'hue':[hue],
        'od280/od315_of_diluted_wines':[od280],
        'proline':[proline]

    })

    prediction = model.predict(input_df)

    labels = {
        0: "🍷 Wine Class 0",
        1: "🍷 Wine Class 1",
        2: "🍷 Wine Class 2"
    }

    st.success(f"Prediction: {labels[prediction[0]]}")