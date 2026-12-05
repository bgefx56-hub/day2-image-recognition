import streamlit as st
from openai import OpenAI
import base64
st.set_page_config(page_title="ChatBot", page_icon="🤖")
st.title("🤖 Talk with Karuppu")
st.caption("Ethavathu kelunga(but in English). One Conversation.")

client = OpenAI(
        api_key=st.secrets["GROQ_API_KEY"],
            base_url="https://api.groq.com/openai/v1"
            )


file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])

if file:
        st.image(file)
        if st.button("Identify"):
                b64 = base64.b64encode(file.getvalue()).decode()
                data_url = f"data:{file.type};base64,{b64}"
                with st.spinner("Analyzing..."):
                        reply = client.chat.completions.create(
                                model="qwen/qwen3.8-27b",
                                messages=[{
                                        "role": "user",
                                        "content": [
                                        {"type": "text", "text": "What is in this image? Answer in 3 short lines."},
                                        {"type": "image_url", "image_url": {"url": data_url}},
                                          ],
                                          }],
                                         ).choices[0].message.content
                st.write(reply)