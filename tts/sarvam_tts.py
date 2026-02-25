import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")
API_URL = "https://api.sarvam.ai/text-to-speech/stream"


def stream_tts_to_file(
    text,
    target_language_code="hi-IN",
    speaker="shubh",
    model="bulbul:v3",
    pace=1.1,
    output_path="output.mp3",
):
    if not API_KEY:
        raise ValueError("SARVAM_API_KEY not found in .env file")

    headers = {
        "api-subscription-key": API_KEY,
        "Content-Type": "application/json",
    }

    payload = {
        "text": text,
        "target_language_code": target_language_code,
        "speaker": speaker,
        "model": model,
        "pace": pace,
        "speech_sample_rate": 22050,
        "output_audio_codec": "mp3",
        "enable_preprocessing": True,
    }

    with requests.post(API_URL, headers=headers, json=payload, stream=True, timeout=60) as response:
        response.raise_for_status()

        with open(output_path, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

    return output_path