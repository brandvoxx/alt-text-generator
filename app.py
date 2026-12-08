import base64
import os

import openai
import streamlit as st

client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

st.title("Alt Text Generator with GPT-4 Vision")

uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "gif"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_column_width=True)

    image_bytes = uploaded_file.read()
    encoded_image = base64.b64encode(image_bytes).decode()
    mime_type = uploaded_file.type or "image/jpeg"

    if st.button("Generate Alt Text"):
        with st.spinner("Generating alt text..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Describe the following image in a detailed way suitable for alt text."},
                            {"type": "image_url", "image_url": {"url": f"data:{mime_type};base64,{encoded_image}"}},
                        ],
                    }
                ],
            )
            alt_text = response.choices[0].message.content
            st.text_area("Generated Alt Text", value=alt_text, height=150)
