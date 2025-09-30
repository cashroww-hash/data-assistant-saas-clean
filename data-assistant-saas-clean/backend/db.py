import sqlite3

def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    email TEXT,
                    password TEXT,
                    subscription TEXT
                )""")
    conn.commit()
    conn.close()

def update_user_subscription(user_id, status):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("UPDATE users SET subscription=? WHERE id=?", (status, user_id))
    conn.commit()
    conn.close()
