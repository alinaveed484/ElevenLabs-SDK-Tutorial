import streamlit as st
from elevenlabs import ElevenLabs
from dotenv import load_dotenv
import os

load_dotenv() # Loads variables from .env
api_key = os.getenv("ELEVEN_LAB_KEY")

# --- Initialize ElevenLabs client ---
client = ElevenLabs(api_key=api_key)  # replace with your key

st.title("ElevenLabs Text-to-Speech Demo")

# --- Sidebar Controls ---
st.sidebar.header("Voice Settings")

stability = st.sidebar.slider("Stability", 0.0, 1.0, 0.5, 0.05)
similarity = st.sidebar.slider("Clarity / Similarity Boost", 0.0, 1.0, 0.7, 0.05)
speed = st.sidebar.slider("Speaking Rate", 0.5, 2.0, 1.0, 0.05)

# --- Dropdown for voices ---
# Fetch all voices
all_voices_response = client.voices.get_all()

# Access the list of Voice objects via the attribute
voice_objects = all_voices_response.voices  # this is a list of Voice instances

# Extract names for dropdown
voices_list = [v.name for v in voice_objects]

selected_voice = st.selectbox("Choose a Voice", voices_list)

# --- Dropdown for models ---
models_list = ["eleven_multilingual_v2", "eleven_monolingual_v1", "eleven_multilingual_v1"]  # Add more if available
selected_model = st.selectbox("Choose a Model", models_list)

# --- Text Input ---
text = st.text_area("Enter text to convert to speech:", "Hello! This is ElevenLabs in Streamlit.")

# --- Generate Button ---
if st.button("Generate Speech"):
    with st.spinner("Generating audio..."):
        audio = client.generate(
            text=text,
            voice="Rachel",   # you can change this to any available voice
            model="eleven_multilingual_v2",
            voice_settings={
                "stability": stability,
                "similarity_boost": similarity,
                "style": 0.0,
                "use_speaker_boost": True,
            },
            # Speed is controlled at generation
            # Newer models accept `speaking_rate`
            speaking_rate=speed
        )

        # Save audio file
        output_file = "output.mp3"
        with open(output_file, "wb") as f:
            f.write(audio)

        st.success("✅ Audio generated!")
        st.audio(output_file, format="audio/mp3")