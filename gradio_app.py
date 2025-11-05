import gradio as gr
import requests

API_URL = "http://localhost:8080/chat"


def chatbot(message, history):
    payload = {"query": message}
    response = requests.post(API_URL, json=payload)
    response.raise_for_status()
    data = response.json()

    return data["response"]


gr.ChatInterface(fn=chatbot, type="messages").launch()
