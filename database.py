import sqlite3
import hashlib

# ---------------- CONNECTION ----------------
def connect():
    return sqlite3.connect("finance.db", check_same_thread=False)

# ---------------- USER TABLE ----------------
def create_user_table():
    conn = connect()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password BLOB
        )
    """)
    conn.commit()
    conn.close()

def register_user(username, password):
    conn = connect()
    c = conn.cursor()
    hashed = hashlib.sha256(password.encode()).hexdigest()
    c.execute("INSERT INTO users (username, password) VALUES (?, ?)",
              (username, hashed))
    conn.commit()
    conn.close()

def login_user(username, password):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=?", (username,))
    user = c.fetchone()
    conn.close()

    if user:
        if hashlib.sha256(password.encode()).hexdigest() == user[2]:
            return user
    return None

# ---------------- FINANCE TABLE ----------------
def create_table():
    conn = connect()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS finance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            income REAL,
            expenses REAL,
            savings REAL,
            debt REAL,
            score REAL,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()

def insert_data(user_id, income, expenses, savings, debt, score, category):
    conn = connect()
    c = conn.cursor()
    c.execute("""
        INSERT INTO finance (user_id, income, expenses, savings, debt, score, category)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, income, expenses, savings, debt, score, category))
    conn.commit()
    conn.close()

def fetch_user_financial_data(user_id):
    conn = connect()
    c = conn.cursor()

    c.execute("""
        SELECT income, expenses, savings, debt
        FROM finance
        WHERE user_id = ?
        ORDER BY id DESC LIMIT 1
    """, (user_id,))

    data = c.fetchone()
    conn.close()
    return data
def fetch_data(user_id):
    conn = connect()
    c = conn.cursor()
    c.execute("SELECT * FROM finance WHERE user_id=?", (user_id,))
    data = c.fetchall()
    conn.close()
    return data
def delete_user_data(user_id):
    conn = connect()
    c = conn.cursor()
    c.execute("DELETE FROM finance WHERE user_id=?", (user_id,))
    conn.commit()
    conn.close()
def create_goals_table():
    conn = connect()
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS goals (
            goal_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            goal_name TEXT,
            target_amount REAL,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
def add_goal(user_id, goal_name, target_amount):
    conn = connect()
    c = conn.cursor()

    c.execute(
        "INSERT INTO goals (user_id, goal_name, target_amount) VALUES (?, ?, ?)",
        (user_id, goal_name, target_amount)
    )

    conn.commit()
    conn.close()
def fetch_goals(user_id):
    conn = connect()
    c = conn.cursor()

    c.execute(
        "SELECT goal_name, target_amount FROM goals WHERE user_id=?",
        (user_id,)
    )

    data = c.fetchall()
    conn.close()

    return data
# ---------------- INITIALIZE DATABASE ----------------
create_user_table()
create_table()
create_goals_table()