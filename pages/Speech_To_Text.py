import streamlit as st
from elevenlabs import ElevenLabs
from dotenv import load_dotenv
import os

load_dotenv() # Loads variables from .env
api_key = os.getenv("ELEVEN_LAB_KEY")

# --- Initialize ElevenLabs client ---
client = ElevenLabs(api_key=api_key)  # replace with your key

st.title("📝 ElevenLabs Speech-to-Text Demo")

st.write("Upload an audio file (MP3/WAV) or record using the microphone to transcribe.")

# --- File Uploader ---
audio_file = st.file_uploader("Upload Audio", type=["mp3", "wav", "m4a"])

if audio_file is not None:
    st.audio(audio_file, format="audio/mp3")

    if st.button("Transcribe Audio"):
        with st.spinner("Transcribing..."):
            transcript = client.speech_to_text.convert(
                file=audio_file,     # Pass file directly
                model="scribe_v1"    # Latest ElevenLabs transcription model
            )

            st.success("✅ Transcription Complete!")
            st.text_area("Transcript:", transcript.text, height=200)
