# MultiModel
# A model/LLM which can process all text, image, audio, and video.
# eg: Gemini is a multi-modal model

# libraries
import streamlit as st
import base64

from dotenv import load_dotenv # will help to load API key.
from langchain_google_genai import ChatGoogleGenerativeAI


# lopading the API key from .env file
load_dotenv()



# intitalize the model
model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-flash-lite"

)
import requests

try:
    response = requests.get(
        "https://ipinfo.io/json",
        timeout=10
    )

    print("RENDER SERVER LOCATION:")
    print(response.json())

except Exception as e:
    print("Location detection failed:", e)

# display the response in a professional way
def display_response(response):

    content = response.content

    # Extract text from response
    if isinstance(content, str):
        output = content

    elif isinstance(content, list):
        output = "\n".join(
            item["text"]
            for item in content
            if isinstance(item, dict) and "text" in item
        )

    else:
        output = str(content)

    # Display professional text output
    st.markdown("---")
    st.subheader("🤖 AI Response")
    st.markdown(output)

# Building frontend of the application
st.title("MultiModal System")

st.subheader("Choose the input data format")
option = st.selectbox("Choose data type", ["Text", "Image", "Audio", "Video","Document"])

if option == "Text":
    text = st.text_area("Enter your text here")
    if st.button("Submit"):
        response = model.invoke(text)
        display_response(response)
# processs the image data
elif option == "Image":
    image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    question = st.text_input("Ask me anything about the image")
    if st.button("Press"):
        image_bytes = image.read() # reading the image in byte format
        # compose the prompt for the model
        message = [
            {
                "type" : "text",
                "text" : question
            },
            {
                "type" : "image_url",
                "image_url" : (
                f"data: {image.type};"
                f"base64,"
                f"{__import__("base64").b64encode(image_bytes).decode(  )}"
            )

            }
        ]
        response = model.invoke([{"role": "user", "content": message}])
        display_response(response)


# lets process the audio data
elif option == "Audio":
    audio = st.file_uploader("Upload an audio file", type=["mp3", "wav","m4a","mpeg"])
    question = st.text_input("Ask me anything about the audio")
    if st.button("Press for Audio") and audio:
        st.audio(audio)

        message = [
            {
                "type" : "text",
                "text" : question
            },
            {
                "type" : "media",
                "mime_type" : audio.type,
                "data":__import__('base64').b64encode(audio.getvalue()).decode()
              
            
            }
        ]

        response = model.invoke([{"role": "user", "content": message}])
        display_response(response)

# Process the  video 
elif option == "Video":
    video = st.file_uploader("Upload a video file", type=["mp4", "mov", "avi"])
    question = st.text_input("Ask me anything about the video")
    if st.button("Press for Video") and video:
        st.video(video)

        message = [
            {
                "type" : "text",
                "text" : question
            },
            {
                "type" : "media",
                "mime_type" : video.type,
                "data":__import__('base64').b64encode(video.getvalue()).decode()
              
            }
        ]

        response = model.invoke([{"role": "user", "content": message}])
        display_response(response)

# sample code for processing the document data

elif option == "Document":
    document = st.file_uploader("Upload a document file", type=["pdf", "docx", "txt"])
    question = st.text_input("Ask me anything about the document")
    if st.button("Press for Document") and document:
        message = [
            {
                "type" : "text",
                "text" : question
            },
            {
                "type" : "media",
                "mime_type" : document.type,
                "data":__import__('base64').b64encode(document.getvalue()).decode()
              
            }
        ]

        response = model.invoke([{"role": "user", "content": message}])
        display_response(response)
        
        

except Exception as e:
    print("IP detection error:", e)
