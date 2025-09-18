import sqlite3


def init_db():
    conn = sqlite3.connect('tourist_management.db')
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tourists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            interest TEXT
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tourist_name TEXT,
            feedback TEXT,
            rating INTEGER
        )
    """)
    conn.commit()
    conn.close()


def add_tourist(name, email, interest):
    conn = sqlite3.connect('tourist_management.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tourists (name, email, interest) VALUES (?, ?, ?)", (name, email, interest))
    conn.commit()
    conn.close()


def get_all_tourists():
    conn = sqlite3.connect('tourist_management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name, interest FROM tourists")
    data = cursor.fetchall()
    conn.close()
    return data


def save_feedback(tourist_name, feedback, rating):
    conn = sqlite3.connect('tourist_management.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO feedback (tourist_name, feedback, rating) VALUES (?, ?, ?)", (tourist_name, feedback, rating))
    conn.commit()
    conn.close()


def get_all_feedback():
    conn = sqlite3.connect('tourist_management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT tourist_name, feedback, rating FROM feedback")
    data = cursor.fetchall()
    conn.close()
    return data
