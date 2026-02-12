import streamlit as st
from vision_client import analyze_image
from utils import load_image, format_results
import json

st.set_page_config(page_title="Image Analyzer - Azure Vision", layout="wide")

st.title("Image Analyzer App (Azure Vision API)")

option = st.radio("Choose input type:", ["Upload Image", "Image URL"])

image_bytes = None
image_url = None

if option == "Upload Image":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)
        image_bytes = load_image(uploaded_file)

else:
    image_url = st.text_input("Enter Image URL")
    if image_url:
        st.image(image_url, caption="Image from URL", use_column_width=True)

if st.button("Analyze Image"):
    if not image_bytes and not image_url:
        st.error("Please provide an image or URL.")
    else:
        with st.spinner("Analyzing image..."):
            result = analyze_image(image_bytes=image_bytes, image_url=image_url)
            formatted = format_results(result)

        st.subheader("Image Tags")
        for tag, conf in formatted["tags"]:
            st.write(f"{tag} ({conf}%)")

        st.subheader("Image Caption")
        st.write(formatted["caption"])
        st.write(f"Confidence: {formatted['caption_confidence']}%")

        st.subheader("Objects Detected")
        if formatted["objects"]:
            st.write(", ".join(formatted["objects"]))
        else:
            st.write("No objects detected")

        st.subheader("Colors")
        st.write("Dominant Colors:", formatted["colors"]["dominant_colors"])
        st.write("Accent Color:", formatted["colors"]["accent_color"])

        st.subheader("Raw API Response")
        st.json(result)

        st.download_button(
            label="Download Raw JSON",
            data=json.dumps(result, indent=2),
            file_name="vision_result.json",
            mime="application/json"
        )
