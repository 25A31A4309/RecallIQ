import os
import streamlit as st
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()


def get_secret(name):
    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets[name]
    except Exception:
        return None


API_KEY = get_secret("HINDSIGHT_API_KEY")
BASE_URL = get_secret("HINDSIGHT_BASE_URL")
BANK_ID = get_secret("HINDSIGHT_BANK_ID")


def get_client():
    if not API_KEY:
        raise ValueError("Hindsight API key is missing")

    if not BASE_URL or not BANK_ID:
        raise ValueError("Hindsight URL or Bank ID is missing")

    return Hindsight(
        base_url=BASE_URL,
        api_key=API_KEY
    )


def store_memory(content):
    client = get_client()

    try:
        return client.retain(
            bank_id=BANK_ID,
            content=content
        )
    finally:
        client.close()


def search_memories(query):
    client = get_client()

    try:
        result = client.recall(
            bank_id=BANK_ID,
            query=query
        )

        if result.results:
            return [memory.text for memory in result.results]

        return []

    finally:
        client.close()