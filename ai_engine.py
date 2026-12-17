import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


def get_secret(name):
    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets[name]
    except Exception:
        return None


GROQ_API_KEY = get_secret("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing")

client = Groq(api_key=GROQ_API_KEY)


def get_ai_response(user_message, memories=None):
    memories = memories or []

    memory_context = "\n".join(
        str(item) for item in memories
    )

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
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content

    except Exception as error:
        return f"AI response failed: {error}"