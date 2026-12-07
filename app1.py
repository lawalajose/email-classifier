import streamlit as st
import joblib

# Load the trained model and vectorizer
model = joblib.load("spam_classifier.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Page configuration
st.set_page_config(page_title="Email Spam Detector", page_icon="📧")

# Application title
st.title("📧 Email Spam Detector")

st.write("Enter an email message below to find out " "whether it is Spam or Ham.")

# Email input
email = st.text_area(
    "Enter your email message:", placeholder="Type or paste your email here..."
)

# Prediction button
if st.button("Check Email"):

    if email.strip() == "":
        st.warning("Please enter an email message.")

    else:
        # Transform email using saved vectorizer
        email_vector = vectorizer.transform([email])

        # Make prediction
        prediction = model.predict(email_vector)[0]

        # Display result
        if prediction == "spam":
            st.error("🚨 This email is SPAM!")
        else:
            st.success("✅ This email is HAM (Not Spam)!")
