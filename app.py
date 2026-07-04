import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Intrusion Detection System")
st.title("Cybersecurity Intrusion Detection System")

# Load pipeline
pipeline = joblib.load("intrusion_pipeline.pkl")

uploaded_file = st.file_uploader("Upload Network Log CSV", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data")
    st.dataframe(df.head())

    X = df.drop(columns=["session_id"])

    probs = pipeline.predict_proba(X)[:, 1]

    threshold = 0.7
    predictions = (probs >= threshold).astype(int)

    df["Attack_Probability"] = probs
    df["Prediction"] = ["Suspicious" if p == 1 else "Normal" for p in predictions]


    st.subheader("Prediction Results")
    st.dataframe(df)

    st.warning(f"⚠️ Suspicious Sessions Detected: {sum(predictions)}")
