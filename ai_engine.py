
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def get_config(name):
    try:
        return st.secrets.get(name, os.getenv(name))
    except Exception:
        return os.getenv(name)


GROQ_API_KEY = get_config("GROQ_API_KEY")


def get_ai_response(user_message, memories=None):
    if not GROQ_API_KEY:
        return "Groq API key is missing."

    memories = memories or []

    memory_context = "\n".join(str(item) for item in memories)

    prompt = f"""
You are RecallIQ, an intelligent AI assistant
with long-term memory.

Use the following stored memories when relevant:

{memory_context}

User message:
{user_message}

Instructions:
- Give helpful and natural responses.
- Use relevant memories to personalize answers.
- Do not invent personal information.
- If no relevant memory exists, answer normally.
"""

    try:
        client = Groq(api_key=GROQ_API_KEY)

        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content
except Exception as error:
    st.error(f"Groq Error: {type(error).__name__}: {error}")
    st.exception(error)
    return f"AI response failed: {type(error).__name__}: {error}"