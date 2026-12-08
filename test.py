# Libraries
import streamlit as st
import base64
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Load API key from .env
load_dotenv()

# Initialize the model
model = ChatGoogleGenerativeAI(
    model= "gemini-3.5-flash-lite"
)

# Frontend
st.title("Multimodal System")

st.subheader("Choose the input data format")

option = st.selectbox(
    "Choose data type",
    ["Text", "Image", "Audio", "Video"]
)

# Text processing
if option == "Text":

    text = st.text_area("Enter your text here")

    if st.button("Submit"):

        if text.strip():

            with st.spinner("Generating response..."):
                response = model.invoke(text)

            st.write(response.content)

        else:
            st.warning("Please enter some text.")

# Image processing
elif option == "Image":

    image = st.file_uploader(
        "Upload an image",
        type=["jpg", "jpeg", "png"]
    )

    question = st.text_input("Ask me anything about the image")

    if st.button("Submit"):

        if image is None:
            st.warning("Please upload an image.")

        elif not question.strip():
            st.warning("Please enter a question.")

        else:

            # Read image bytes
            image_bytes = image.getvalue()

            # Convert image bytes into Base64
            encoded_image = base64.b64encode(
                image_bytes
            ).decode("utf-8")

            # Create image data URI
            image_url = (
                f"data:{image.type};base64,{encoded_image}"
            )

            # Prepare multimodal message
            message = [
                {
                    "type": "text",
                    "text": question
                },
                {
                    "type": "image_url",
                    "image_url": image_url
                }
            ]

            # Send message to Gemini
            with st.spinner("Analyzing image..."):

                response = model.invoke([
                    HumanMessage(content=message)
                ])

            st.write(response.content)