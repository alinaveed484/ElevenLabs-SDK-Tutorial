import streamlit as st

st.title("ElevenLabs Text-to-Speech Demo")

# --- Sidebar Controls ---
st.sidebar.header("Voice Settings")

stability = st.sidebar.slider("Stability", 0.0, 1.0, 0.5, 0.05)
similarity = st.sidebar.slider("Clarity / Similarity Boost", 0.0, 1.0, 0.7, 0.05)
speed = st.sidebar.slider("Speaking Rate", 0.5, 2.0, 1.0, 0.05)

# --- Text Input ---
text = st.text_area("Enter text to convert to speech:", "Hello! This is ElevenLabs in Streamlit.")

# --- Generate Button ---
if st.button("Generate Speech"):
    with st.spinner("Generating audio..."):
        # audio = client.generate(
        #     text=text,
        #     voice="Rachel",   # you can change this to any available voice
        #     model="eleven_multilingual_v2",
        #     voice_settings={
        #         "stability": stability,
        #         "similarity_boost": similarity,
        #         "style": 0.0,
        #         "use_speaker_boost": True,
        #     },
        #     # Speed is controlled at generation
        #     # Newer models accept `speaking_rate`
        #     speaking_rate=speed
        # )

        # Save audio file
        output_file = "output.mp3"
        with open(output_file, "wb") as f:
            f.write(audio)

        st.success("✅ Audio generated!")
        st.audio(output_file, format="audio/mp3")