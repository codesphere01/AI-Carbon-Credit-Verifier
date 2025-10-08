# import sqlite3
# import os

# DB_FILE = "./data/carbon.db"

# def init_db():
#     os.makedirs("./data", exist_ok=True)
#     conn = sqlite3.connect(DB_FILE)
#     cur = conn.cursor()

#     # Users table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         aadhar TEXT UNIQUE,
#         pan TEXT UNIQUE,
#         email TEXT UNIQUE,
#         password TEXT,
#         wallet_address TEXT,
#         private_key TEXT,
#         verified INTEGER DEFAULT 0
#     )
#     """)

#     # Credits table
#     cur.execute("""
#     CREATE TABLE IF NOT EXISTS credits (
#         user_id INTEGER PRIMARY KEY,
#         balance INTEGER DEFAULT 0,
#         FOREIGN KEY(user_id) REFERENCES users(id)
#     )
#     """)

#     conn.commit()
#     conn.close()



import sqlite3

DB_PATH = "backend.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    c = conn.cursor()

    # Users table
    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        aadhar TEXT UNIQUE NOT NULL,
        pan TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        wallet TEXT UNIQUE NOT NULL,
        balance INTEGER DEFAULT 0
    )
    """)

    # Buyer listings
    c.execute("""
    CREATE TABLE IF NOT EXISTS buyers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        credits INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    # Seller listings
    c.execute("""
    CREATE TABLE IF NOT EXISTS sellers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        credits INTEGER NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()
