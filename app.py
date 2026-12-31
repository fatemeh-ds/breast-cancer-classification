import streamlit as st
st.title("Breast cancer classification")
st.write("Enter the tumor features in the sidebar and click Predict.")
import joblib
import os
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
data = load_breast_cancer()
scaler = StandardScaler()
scaler.fit(data.data)
model_path = os.path.join(os.path.dirname(__file__), "models", "final_svm_model.pkl")
model = joblib.load(model_path)
st.sidebar.header("Input features")
inputs = []
for i, name in enumerate(data.feature_names):
    value = st.sidebar.number_input(name, value=float(data.data[:, i].mean()))
    inputs.append(value)
if st.button("Predict"):
    scaled = scaler.transform([inputs])
    prediction = model.predict(scaled)[0]
    label = "malignant" if prediction == 1 else "benign"
    confidence = model.predict_proba(scaled)[0].max() * 100
    _= st.error("Prediction: " + label) if label == "malignant" else st.success("Prediction: " + label)
    st.write(f"Confidence: {confidence:.1f}%")
