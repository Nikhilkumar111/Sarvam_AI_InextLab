import streamlit as st
from tts.sarvam_tts import stream_tts_to_file
import os

st.set_page_config(page_title="Sarvam AI TTS", page_icon="🎙️", layout="centered")

st.title("🎙️ Sarvam AI Text-to-Speech")
st.write("Convert text into natural speech using Sarvam AI")

text = st.text_area(
    "Enter your text",
    value="Hello! This is a streaming text-to-speech example.",
    height=150,
)

col1, col2 = st.columns(2)

with col1:
    lang = st.selectbox("Language", ["hi-IN", "en-IN"])

with col2:
    pace = st.slider("Speech Speed", 0.5, 1.5, 1.1, 0.1)

speaker = st.selectbox("Voice", ["shubh"])
model = st.selectbox("Model", ["bulbul:v3"])

if st.button("🎧 Generate Speech"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            with st.spinner("Generating audio..."):
                output_file = stream_tts_to_file(
                    text=text,
                    target_language_code=lang,
                    speaker=speaker,
                    model=model,
                    pace=pace,
                    output_path="output.mp3",
                )

            st.success("Audio generated successfully!")
            st.audio(output_file)

            with open(output_file, "rb") as f:
                st.download_button(
                    label="⬇️ Download MP3",
                    data=f,
                    file_name="sarvam_tts.mp3",
                    mime="audio/mpeg",
                )

        except Exception as e:
            st.error(f"Error: {e}")