"""Step 4: Meeting companion - transcribe audio with Whisper, then list the
key points with an IBM watsonx LLM, all behind a Gradio web page."""
import warnings

import gradio as gr
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_core.prompts import PromptTemplate
from langchain_ibm import WatsonxLLM
from transformers import pipeline
from transformers.utils import logging as hf_logging

import settings

hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")
settings.check_watsonx()

#######------------- LLM -------------####
params = {
    GenParams.MAX_NEW_TOKENS: 700,
    GenParams.TEMPERATURE: 0.1,
}
llm_model = WatsonxLLM(
    model_id=settings.WATSONX_MODEL_ID,
    url=settings.WATSONX_URL,
    apikey=settings.WATSONX_APIKEY,
    project_id=settings.WATSONX_PROJECT_ID,
    params=params,
)

#######------------- Prompt Template -------------####
temp = """List the key points with details from the following context:
{context}"""
pt = PromptTemplate(input_variables=["context"], template=temp)
prompt_to_llm = pt | llm_model

#######------------- Speech2text -------------####
# Load Whisper once at start-up instead of on every upload
pipe = pipeline(
    "automatic-speech-recognition",
    model=settings.WHISPER_MODEL,
    chunk_length_s=30,
)


def transcript_audio(audio_file):
    if not audio_file:
        return "Please upload an audio file first."
    transcript_txt = pipe(audio_file, batch_size=8)["text"]
    # Merge the transcript into the prompt and send it to the LLM
    return prompt_to_llm.invoke({"context": transcript_txt})


#######------------- Gradio -------------####
audio_input = gr.Audio(sources="upload", type="filepath")
output_text = gr.Textbox(label="Key points", lines=18)

iface = gr.Interface(
    fn=transcript_audio,
    inputs=audio_input,
    outputs=output_text,
    title="Audio Transcription App",
    description="Upload the audio file",
)
iface.launch(server_name=settings.GRADIO_HOST, server_port=settings.GRADIO_PORT)
