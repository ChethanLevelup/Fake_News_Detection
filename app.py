import streamlit as st
import pickle
from NewsDet import transform_text

with open("model.pkl", "rb") as file:
    model = pickle.load(file)

with open("vectorizer.pkl", "rb") as file:
    vectorizer = pickle.load(file)

st.set_page_config(
    page_title="Fake News Detection",
    page_icon="🔍",
    layout="centered"
)

st.title("🔍 Fake News Detection")

st.write("Predict whether a news is Fake or Real")
st.divider()

message = st.text_area(
    "Enter your News Text",
    height=180,
    placeholder="Example: Breaking News!!..."
)

if st.button("Predict", use_container_width=True):
    if message.strip() == "":
        st.warning("Please enter a message.")
    else:
        transformed_message = transform_text(message)
        vector = vectorizer.transform([transformed_message])
        prediction = model.predict(vector)[0]

        st.subheader("Prediction")

        if prediction == 1:
            st.success("✅ Real News")
        else:
            st.error("🚫 Fake News")

