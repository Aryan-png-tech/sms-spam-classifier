import streamlit as st
import joblib as jl

model = jl.load("model.joblib")
vectorizer = jl.load("vectorizer.joblib")

st.title("SMS Spam Classifier")
user_input = st.text_area("Enter your message here:")

if st.button("Check"):
    if user_input.strip() == "":
        st.warning("Please type a message.")
    else:
        X_new = vectorizer.transform([user_input])
        result = model.predict(X_new)[0]
        if result == "spam":
            st.error("This looks like SPAM")
        else:
            st.success("This looks like HAM")