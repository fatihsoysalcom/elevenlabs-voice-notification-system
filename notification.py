import os
import requests
import tempfile
import subprocess

# ElevenLabs API configuration
API_KEY = os.getenv("ELEVENLABS_API_KEY", "your_api_key_here")
VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # Default Rachel voice

def text_to_speech_notification(text: str):
    """
    Sends text to ElevenLabs API to generate a natural human-like voice notification,
    then plays it locally.
    """
    if API_KEY == "your_api_key_here":
        print("Please set your ELEVENLABS_API_KEY environment variable.")
        return

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": API_KEY
    }

    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {
            "stability": 0.5,
            "similarity_boost": 0.75
        }
    }

    print(f"Generating audio notification for: '{text}'...")
    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 200:
        # Save the audio stream to a temporary file and play it
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            f.write(response.content)
            temp_filename = f.name

        print("Playing notification audio...")
        play_audio(temp_filename)
        
        # Clean up temporary file
        os.unlink(temp_filename)
    else:
        print(f"Error: {response.status_code} - {response.text}")

def play_audio(filepath: str):
    """Cross-platform helper to play MP3 audio files."""
    if os.name == 'posix':
        # macOS or Linux
        player = "afplay" if os.uname().sysname == "Darwin" else "mpg123"
        subprocess.run([player, filepath], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif os.name == 'nt':
        # Windows
        os.startfile(filepath)

if __name__ == "__main__":
    # Example integration for an e-commerce order alert
    sample_alert = "Yeni siparişiniz var! Lütfen sipariş panelini kontrol edin."
    text_to_speech_notification(sample_alert)
