import streamlit as st
import joblib
import os

# Load model and vectorizer
model = joblib.load(os.path.join("..", "email_classifier_model.pkl"))
vectorizer = joblib.load(os.path.join("..", "vectorizer.pkl")) if os.path.exists(os.path.join("..", "vectorizer.pkl")) else None

st.title("Email Spam Classification Demo")
st.write("Test your email text to see if it's spam or not.")

user_input = st.text_area("Enter email text:")

if st.button("Predict"):
    if not user_input.strip():
        st.warning("Please enter some email text.")
    elif vectorizer is None:
        st.error("Vectorizer file not found. Please export and place 'vectorizer.pkl' in the parent directory.")
    else:
        # Transform input and predict
        input_counts = vectorizer.transform([user_input])
        prediction = model.predict(input_counts)
        label = "Spam" if prediction[0] == 1 else "Not Spam"
        st.success(f"Prediction: {label}")