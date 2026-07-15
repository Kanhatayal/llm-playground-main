import os
from groq import Groq
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

_client = None

def get_groq_client():
    global _client

    if _client is not None:
        return _client

    api_key = None
    try:
        api_key = st.secrets.get("GROQ_API_KEY")
    except (AttributeError, StreamlitSecretNotFoundError):
        api_key = None

    if not api_key:
        api_key = os.environ.get("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not configured. Set it in Streamlit secrets or the GROQ_API_KEY environment variable."
        )

    _client = Groq(api_key=api_key)
    return _client


def generate_response(prompt, model, temperature, top_p):
    client = get_groq_client()

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model=model,
        temperature=temperature,
        top_p=top_p,
    )

    return chat_completion.choices[0].message.content