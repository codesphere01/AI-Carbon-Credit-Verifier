import sqlite3
import os

DB = "backend.db"

def init_db():
    need_init = not os.path.exists(DB)
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        aadhar TEXT UNIQUE NOT NULL,
        pan TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        wallet TEXT UNIQUE NOT NULL,
        private_key TEXT NOT NULL,
        password_hash TEXT NOT NULL,
        balance INTEGER DEFAULT 0
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS listings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        listing_id_onchain INTEGER,
        seller_wallet TEXT NOT NULL,
        credits INTEGER NOT NULL,
        price INTEGER NOT NULL,
        active INTEGER DEFAULT 1
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        buyer_wallet TEXT NOT NULL,
        seller_wallet TEXT NOT NULL,
        credits INTEGER NOT NULL,
        total_price INTEGER NOT NULL,
        tx_hash TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()
    if need_init:
        print("✅ Created backend.db and tables")
    else:
        print("ℹ️ backend.db exists")

if __name__ == "__main__":
    init_db()
