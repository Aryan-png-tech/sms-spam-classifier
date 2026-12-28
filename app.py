import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("model.joblib")
vectorizer = joblib.load("vectorizer.joblib")

# Page configuration
st.set_page_config(
    page_title="SMS Spam Classifier",
    page_icon="📩",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
/* Main background */
.stApp {
    background-color: #f0f5fa;
    color: #1e293b;
}

/* Headings */
h1, h2, h3 {
    color: #173b5e !important;
}

/* Normal text and labels */
p, label, .stMarkdown, .stCaption {
    color: #26384a !important;
}

/* Text input area */
.stTextArea textarea {
    background-color: #ffffff !important;
    color: #172b3c !important;
    border: 1px solid #9bb8d0;
    border-radius: 10px;
}

/* Placeholder text */
.stTextArea textarea::placeholder {
    color: #64748b !important;
    opacity: 1;
}

/* Button */
.stButton > button {
    background-color: #3578a8 !important;
    color: #ffffff !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    border-radius: 6px !important;
    border: none !important;
    padding: 8px 18px !important;
}

.stButton > button p {
    color: #ffffff !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    background-color: #24527a !important;
    color: #ffffff !important;
}

/* Footer */
.stCaption {
    color: #526579 !important;}

.stAlert {
    background-color: #512b2b !important;
    color: #ffffff !important;
}

.stAlert p,
.stAlert div,
.stAlert span {
    color: #ffffff !important;
}
/* Ham (Genuine) Message */
.stAlert[data-baseweb="notification"] {
    color: white !important;
}

.stAlert[data-baseweb="notification"] p,
.stAlert[data-baseweb="notification"] span,
.stAlert[data-baseweb="notification"] div {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)


# App heading
st.title("📩 SMS Spam Classifier")
st.write("Enter an SMS message below to check whether it is Spam or Ham.")

st.divider()

# Message input
user_input = st.text_area(
    "Enter your message:",
    placeholder="Type or paste your SMS message here...",
    height=130
)

# Classify button
if st.button("Check Message"):
    if user_input.strip() == "":
        st.warning("Please enter a message first.")

    else:
        X_new = vectorizer.transform([user_input])
        result = model.predict(X_new)[0]

        st.subheader("Classification Result")

        if result == "spam":
            st.error("This Message is likely a Spam")
        else:
            st.success("It is a legitimate Message")

# Footer
st.divider()
st.caption("Developed using TF-IDF and Multinomial Naive Bayes.")
