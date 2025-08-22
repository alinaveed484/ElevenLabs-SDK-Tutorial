import os
import signal
import sys
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface
from dotenv import load_dotenv

load_dotenv() # Loads variables from .env

def main():
    # Get your API key and Agent ID from environment variables
    API_KEY = os.environ.get("ELEVEN_LAB_KEY")
    AGENT_ID = os.environ.get("AGENT_ID")

    if not AGENT_ID:
        sys.stderr.write("AGENT_ID environment variable must be set\n")
        sys.exit(1)
    
    if not API_KEY:
        sys.stderr.write("ELEVEN_LAB_KEY not set, assuming the agent is public\n")

    # Initialize ElevenLabs client
    client = ElevenLabs(api_key=API_KEY)

    # Initialize conversation with DefaultAudioInterface
    conversation = Conversation(
        client,
        AGENT_ID,
        requires_auth=bool(API_KEY),
        audio_interface=DefaultAudioInterface(),  # Handles mic input & speaker output
        callback_agent_response=lambda response: print(f"Agent text: {response.text if hasattr(response, 'text') else response}"),
        callback_agent_response_correction=lambda original, corrected: print(f"Correction: {original} -> {corrected}"),
        callback_user_transcript=lambda transcript: print(f"You said: {transcript}"),
    )

    # Start the conversation session
    conversation.start_session()

    # Handle Ctrl+C to end session gracefully
    signal.signal(signal.SIGINT, lambda sig, frame: conversation.end_session())

    # Wait until the session ends
    conversation_id = conversation.wait_for_session_end()
    print(f"Conversation ended. ID: {conversation_id}")


if __name__ == "__main__":
    main()
