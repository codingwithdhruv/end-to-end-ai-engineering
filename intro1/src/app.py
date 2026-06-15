import streamlit as st
from google import genai
from core.config import config

def run_llm(provider, model_name, messages, max_tokens=500):

    if provider == "Google":
        client = genai.Client(api_key=config.GOOGLE_API_KEY)

    if provider == "Google":
        return client.models.generate_content(
            model=model_name,
            contents=[message["content"] for message in messages],
        ).text
    else: return print("Error")