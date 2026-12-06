import streamlit as st
import joblib
import os
import subprocess
import sys

st.set_page_config(
    page_title="Spam Email Classifier",
    page_icon="📧",
    layout="centered"
)

st.title("📧 Spam Email Classifier")
st.write("Machine Learning powered email detection")

if not os.path.exists("spam_model.pkl"):
    st.warning("Training the machine learning model...")
    result = subprocess.run(
        [sys.executable, "train.py"],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        st.error(result.stderr)
        st.stop()
    st.success("Model trained successfully!")

model = joblib.load("spam_model.pkl")

email = st.text_area(
    "Enter your email message:",
    height=200,
    placeholder="Paste your email content here..."
)

if st.button("Check Email", type="primary"):
    if not email.strip():
        st.warning("Please enter an email message.")
    else:
        prediction = model.predict([email])[0]
        probabilities = model.predict_proba([email])[0]
        classes = list(model.classes_)
        confidence = probabilities[classes.index(prediction)]

        st.divider()

        if prediction == "spam":
            st.error("🚨 This email is SPAM!")
        else:
            st.success("✅ This email is NOT SPAM!")

        st.metric(
            "Prediction Confidence",
            f"{confidence * 100:.2f}%"
        )

        st.progress(float(confidence))

st.caption("Built using Python, Scikit-learn and Streamlit.")
