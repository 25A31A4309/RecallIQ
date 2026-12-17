
import sqlite3
from datetime import datetime

DB_NAME = "recalliq.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    connection = get_connection()

    try:
        # Existing follow-up table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS follow_ups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                task TEXT NOT NULL,
                due_date TEXT NOT NULL,
                status TEXT DEFAULT 'Pending'
            )
        """)

        # New customer profile table
        connection.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                category TEXT NOT NULL,
                details TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.commit()

    finally:
        connection.close()


# ---------------- CUSTOMER FUNCTIONS ----------------

def save_customer_record(customer_name, category, details):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO customers
            (customer_name, category, details, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            customer_name.strip(),
            category,
            details.strip(),
            datetime.now().isoformat(timespec="seconds")
        ))

        connection.commit()

    finally:
        connection.close()


def get_all_customers():
    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT id, customer_name, category, details, created_at
            FROM customers
            ORDER BY created_at DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def search_customers(name):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT id, customer_name, category, details, created_at
            FROM customers
            WHERE customer_name LIKE ?
            ORDER BY created_at DESC
        """, (f"%{name}%",))

        return cursor.fetchall()

    finally:
        connection.close()


def get_customer_records(customer_name):
    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT id, customer_name, category, details, created_at
            FROM customers
            WHERE customer_name = ? COLLATE NOCASE
            ORDER BY created_at DESC
        """, (customer_name.strip(),))

        return cursor.fetchall()

    finally:
        connection.close()


# ---------------- FOLLOW-UP FUNCTIONS ----------------

def add_follow_up(customer_name, task, due_date):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO follow_ups
            (customer_name, task, due_date, status)
            VALUES (?, ?, ?, 'Pending')
        """, (customer_name, task, due_date))

        connection.commit()

    finally:
        connection.close()


def get_all_follow_ups():
    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT id, customer_name, task, due_date, status
            FROM follow_ups
            ORDER BY due_date ASC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def update_follow_up_status(task_id, new_status):
    if new_status not in ("Pending", "Completed"):
        raise ValueError("Invalid follow-up status")

    connection = get_connection()

    try:
        connection.execute("""
            UPDATE follow_ups
            SET status = ?
            WHERE id = ?
        """, (new_status, task_id))

        connection.commit()

    finally:
        connection.close()
