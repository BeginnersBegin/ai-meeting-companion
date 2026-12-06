"""Step 1: Download the sample recording and transcribe it with OpenAI Whisper."""
import warnings
from pathlib import Path

import requests
from transformers import pipeline
from transformers.utils import logging as hf_logging

from settings import WHISPER_MODEL

hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")

URL = ("https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
       "IBMSkillsNetwork-GPXX04C6EN/Testing%20speech%20to%20text.mp3")
AUDIO_FILE = Path(__file__).with_name("downloaded_audio.mp3")

# --- Download the sample audio (skipped if already downloaded) ---
if not AUDIO_FILE.exists():
    response = requests.get(URL, timeout=60)
    if response.status_code == 200:
        AUDIO_FILE.write_bytes(response.content)
        print("File downloaded successfully")
    else:
        raise SystemExit(f"Failed to download the file (HTTP {response.status_code})")

# --- Transcribe it with Whisper ---
# The model (~150 MB for whisper-tiny.en) downloads on the first run only.
pipe = pipeline(
    "automatic-speech-recognition",
    model=WHISPER_MODEL,
    chunk_length_s=30,
)
result = pipe(str(AUDIO_FILE), batch_size=8)["text"]
print(result)
