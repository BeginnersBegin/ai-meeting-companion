"""Gradio warm-up: a tiny text-in, text-out web app."""
import gradio as gr

from settings import GRADIO_HOST, GRADIO_PORT


def greet(name):
    return "Hello " + name + "!"


demo = gr.Interface(fn=greet, inputs="text", outputs="text")
demo.launch(server_name=GRADIO_HOST, server_port=GRADIO_PORT)
