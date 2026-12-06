"""Step 2: Web app that transcribes an uploaded audio file with Whisper."""
import warnings

import gradio as gr
from transformers import pipeline
from transformers.utils import logging as hf_logging

from settings import GRADIO_HOST, GRADIO_PORT, WHISPER_MODEL

hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")

# Load Whisper once at start-up instead of on every upload
pipe = pipeline(
    "automatic-speech-recognition",
    model=WHISPER_MODEL,
    chunk_length_s=30,
)


def transcript_audio(audio_file):
    if not audio_file:
        return "Please upload an audio file first."
    return pipe(audio_file, batch_size=8)["text"]


audio_input = gr.Audio(sources="upload", type="filepath")
output_text = gr.Textbox(label="Transcript", lines=12)

iface = gr.Interface(
    fn=transcript_audio,
    inputs=audio_input,
    outputs=output_text,
    title="Audio Transcription App",
    description="Upload the audio file",
)
iface.launch(server_name=GRADIO_HOST, server_port=GRADIO_PORT)
