-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    aadhar TEXT UNIQUE NOT NULL,
    pan TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    wallet TEXT UNIQUE NOT NULL,
    balance INTEGER DEFAULT 0
);

-- Listings table (credits for sale)
CREATE TABLE IF NOT EXISTS listings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    seller_id INTEGER NOT NULL,
    credits INTEGER NOT NULL,
    price INTEGER NOT NULL,
    active INTEGER DEFAULT 1,
    FOREIGN KEY (seller_id) REFERENCES users (id)
);

-- Transactions table (buy/sell history)
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    buyer_id INTEGER NOT NULL,
    seller_id INTEGER NOT NULL,
    listing_id INTEGER NOT NULL,
    credits INTEGER NOT NULL,
    total_price INTEGER NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (buyer_id) REFERENCES users (id),
    FOREIGN KEY (seller_id) REFERENCES users (id),
    FOREIGN KEY (listing_id) REFERENCES listings (id)
);
