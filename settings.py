"""Shared settings for the Business AI Meeting Companion.

Reads IBM watsonx credentials from environment variables, or from a `.env`
file sitting next to this script (copy .env.example to .env and fill it in).
"""
import os
from pathlib import Path

_ENV_FILE = Path(__file__).with_name(".env")


def _load_env_file():
    if not _ENV_FILE.exists():
        return
    for line in _ENV_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_env_file()

WHISPER_MODEL = os.getenv("WHISPER_MODEL", "openai/whisper-tiny.en")
WATSONX_URL = os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com")
WATSONX_MODEL_ID = os.getenv(
    "WATSONX_MODEL_ID", "meta-llama/llama-4-maverick-17b-128e-instruct-fp8"
)
WATSONX_APIKEY = os.getenv("WATSONX_APIKEY", "")
WATSONX_PROJECT_ID = os.getenv("WATSONX_PROJECT_ID", "")

# 127.0.0.1 opens in your own browser at http://127.0.0.1:7860
# Set GRADIO_HOST=0.0.0.0 to let other PCs on your network reach it.
GRADIO_HOST = os.getenv("GRADIO_HOST", "127.0.0.1")
GRADIO_PORT = int(os.getenv("GRADIO_PORT", "7860"))


def check_watsonx():
    """Stop with a clear message if watsonx credentials are missing."""
    missing = [n for n, v in (("WATSONX_APIKEY", WATSONX_APIKEY),
                              ("WATSONX_PROJECT_ID", WATSONX_PROJECT_ID)) if not v]
    if missing:
        raise SystemExit(
            "Missing watsonx settings: " + ", ".join(missing) + "\n"
            "Copy .env.example to .env and fill in your IBM Cloud API key and "
            "watsonx project ID (see README.md, 'watsonx credentials')."
        )
