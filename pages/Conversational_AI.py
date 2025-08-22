import os
import streamlit as st
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

# --- Streamlit UI ---
st.title("🤖 ElevenLabs Conversational AI Demo")
