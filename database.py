
import os
import streamlit as st
from dotenv import load_dotenv
from supabase import create_client
load_dotenv()

def get_config(name):
    try:
        return st.secrets.get(name, os.getenv(name))
    except Exception:
        return os.getenv(name)


def get_connection():
    url = get_config("SUPABASE_URL")
    key = get_config("SUPABASE_SERVICE_ROLE_KEY")

    if not url or not key:
        raise ValueError("Supabase credentials are missing.")

    return create_client(url, key)


def initialize_database():
    client = get_connection()
    client.table("customers").select("id").limit(1).execute()
    client.table("follow_ups").select("id").limit(1).execute()


def save_customer_record(customer_name, category, details):
    client = get_connection()
    client.table("customers").insert({
        "customer_name": customer_name.strip(),
        "category": category,
        "details": details.strip()
    }).execute()


def get_all_customers():
    client = get_connection()
    result = (
        client.table("customers")
        .select("*")
        .order("created_at", desc=True)
        .execute()
    )

    return [
        (r["id"], r["customer_name"], r["category"],
         r["details"], str(r["created_at"]))
        for r in result.data
    ]


def search_customers(name):
    client = get_connection()
    result = (
        client.table("customers")
        .select("*")
        .ilike("customer_name", f"%{name}%")
        .order("created_at", desc=True)
        .execute()
    )

    return [
        (r["id"], r["customer_name"], r["category"],
         r["details"], str(r["created_at"]))
        for r in result.data
    ]


def get_customer_records(customer_name):
    client = get_connection()
    result = (
        client.table("customers")
        .select("*")
        .ilike("customer_name", customer_name.strip())
        .order("created_at", desc=True)
        .execute()
    )

    return [
        (r["id"], r["customer_name"], r["category"],
         r["details"], str(r["created_at"]))
        for r in result.data
    ]


def add_follow_up(customer_name, task, due_date):
    client = get_connection()
    client.table("follow_ups").insert({
        "customer_name": customer_name.strip(),
        "task": task.strip(),
        "due_date": str(due_date),
        "status": "Pending"
    }).execute()


def get_all_follow_ups():
    client = get_connection()
    result = (
        client.table("follow_ups")
        .select("*")
        .order("due_date")
        .execute()
    )

    return [
        (r["id"], r["customer_name"], r["task"],
         str(r["due_date"]), r["status"])
        for r in result.data
    ]


def update_follow_up_status(task_id, new_status):
    if new_status not in ("Pending", "Completed"):
        raise ValueError("Invalid follow-up status")

    client = get_connection()
    client.table("follow_ups").update({
        "status": new_status
    }).eq("id", task_id).execute()
