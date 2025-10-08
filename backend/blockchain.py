# import json
# import os
# import sqlite3
# from web3 import Web3, Account
# from dotenv import load_dotenv

# load_dotenv()

# WEB3_PROVIDER = os.getenv("WEB3_PROVIDER", "http://127.0.0.1:8545")
# CONTRACT_ADDRESS = os.getenv("CONTRACT_ADDRESS")
# ADMIN_PRIVATE_KEY = os.getenv("ADMIN_PRIVATE_KEY")
# DB_PATH = "backend.db"

# w3 = Web3(Web3.HTTPProvider(WEB3_PROVIDER))

# # Load contract ABI
# with open("contracts/CarbonMarketplace.json") as f:
#     abi = json.load(f)["abi"]

# contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=abi)

# # Admin account
# admin_account = Account.from_key(ADMIN_PRIVATE_KEY)
# admin_address = admin_account.address

# # ----------------- DB Functions -----------------
# def create_user(name, aadhar, pan, email, wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute(
#         "INSERT INTO users (name, aadhar, pan, email, wallet, balance) VALUES (?, ?, ?, ?, ?, 0)",
#         (name, aadhar, pan, email, wallet)
#     )
#     conn.commit()
#     conn.close()

# def get_user(wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT * FROM users WHERE wallet=?", (wallet,))
#     user = c.fetchone()
#     conn.close()
#     return user

# def update_balance(wallet, delta):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("UPDATE users SET balance = balance + ? WHERE wallet = ?", (delta, wallet))
#     conn.commit()
#     conn.close()

# def get_balance(wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT balance FROM users WHERE wallet=?", (wallet,))
#     result = c.fetchone()
#     conn.close()
#     return result[0] if result else None

# # ----------------- Blockchain Functions -----------------
# def sell_credits(seller_address, credits, price_wei):
#     balance = get_balance(seller_address)
#     if balance is None:
#         raise Exception("Seller not found")
#     if balance < credits:
#         raise Exception("Insufficient credits")
#     update_balance(seller_address, -credits)

#     tx = contract.functions.listCredits(credits, price_wei).transact({'from': seller_address})
#     w3.eth.wait_for_transaction_receipt(tx)
#     listing_id = contract.functions.getListingsCount().call() - 1
#     return listing_id

# def buy_credits(buyer_address, listing_id, credits):
#     listing = contract.functions.getListing(listing_id).call()
#     total_price = listing[2] * credits

#     tx = contract.functions.buy(listing_id, credits).transact({
#         'from': buyer_address,
#         'value': total_price
#     })
#     w3.eth.wait_for_transaction_receipt(tx)
#     update_balance(buyer_address, credits)

# def get_listing(listing_id):
#     seller, credits, price, active = contract.functions.getListing(listing_id).call()
#     return {'seller': seller, 'credits': credits, 'price': price, 'active': active}

# def get_all_listings():
#     count = contract.functions.getListingsCount().call()
#     return [get_listing(i) for i in range(count)]

# # ----------------- Admin: Issue Credits -----------------
# def admin_issue_credits(user_wallet, credits):
#     # Update DB balance
#     update_balance(user_wallet, credits)

#     # Optional: on-chain representation
#     # For now, we just keep DB balance as blockchain minting is optional






# import sqlite3

# DB_PATH = "carbon.db"   # Always use carbon.db

# def create_user(name, aadhar, pan, email, wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute(
#         "INSERT INTO users (name, aadhar, pan, email, wallet, balance) VALUES (?, ?, ?, ?, ?, 0)",
#         (name, aadhar, pan, email, wallet),
#     )
#     conn.commit()
#     conn.close()
#     return {"status": "success", "message": "User created successfully"}

# def get_users():
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT id, name, aadhar, pan, email, wallet, balance FROM users")
#     rows = c.fetchall()
#     conn.close()

#     users = []
#     for row in rows:
#         users.append({
#             "id": row[0],
#             "name": row[1],
#             "aadhar": row[2],
#             "pan": row[3],
#             "email": row[4],
#             "wallet": row[5],
#             "balance": row[6]
#         })
#     return users




# database  error 

# import sqlite3
# import json
# from web3 import Web3

# DB_PATH = "backend.db"   # make sure you use backend.db

# # connect to local blockchain
# web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# # load contract ABI
# with open("contracts/CarbonMarketplace.json") as f:
#     artifact = json.load(f)
# abi = artifact["abi"]

# # load deployed contract address
# with open("contracts/CarbonMarketplace-address.json") as f:
#     addr_file = json.load(f)
# contract_address = addr_file["address"]

# contract = web3.eth.contract(address=contract_address, abi=abi)

# # ---------------- DATABASE HELPERS ----------------
# def create_user(name, aadhar, pan, email, wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute(
#         "INSERT INTO users (name, aadhar, pan, email, wallet, balance) VALUES (?, ?, ?, ?, ?, 0)",
#         (name, aadhar, pan, email, wallet),
#     )
#     conn.commit()
#     conn.close()
#     return {"status": "success", "message": "User created successfully"}

# def get_users():
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT id, name, aadhar, pan, email, wallet, balance FROM users")
#     rows = c.fetchall()
#     conn.close()
#     return [
#         {
#             "id": row[0],
#             "name": row[1],
#             "aadhar": row[2],
#             "pan": row[3],
#             "email": row[4],
#             "wallet": row[5],
#             "balance": row[6]
#         }
#         for row in rows
#     ]

# def get_balance(wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT balance FROM users WHERE wallet=?", (wallet,))
#     row = c.fetchone()
#     conn.close()
#     return row[0] if row else None

# def update_balance(wallet, new_balance):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("UPDATE users SET balance=? WHERE wallet=?", (new_balance, wallet))
#     conn.commit()
#     conn.close()

# # ---------------- SYNC WITH BLOCKCHAIN ----------------
# def sync_all_balances():
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT wallet FROM users")
#     wallets = [row[0] for row in c.fetchall()]
#     conn.close()

#     for w in wallets:
#         onchain_balance = contract.functions.balances(w).call()
#         update_balance(w, onchain_balance)
#     return {"status": "success", "synced_wallets": len(wallets)}






# import sqlite3
# import json
# import os
# from web3 import Web3
# from dotenv import load_dotenv

# load_dotenv()

# DB_PATH = "backend.db"   # always use backend.db

# # ---------------- DATABASE INITIALIZER ----------------
# def init_db():
#     need_init = not os.path.exists(DB_PATH)
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT,
#         aadhar TEXT,
#         pan TEXT,
#         email TEXT,
#         wallet TEXT,
#         balance INTEGER DEFAULT 0
#     )
#     """)
#     conn.commit()
#     conn.close()

#     if need_init:
#         print("✅ backend.db created with users table")
#     else:
#         print("ℹ️ backend.db already exists")

# init_db()

# # ---------------- BLOCKCHAIN SETUP ----------------
# web3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

# with open("contracts/CarbonMarketplace.json") as f:
#     artifact = json.load(f)
# abi = artifact["abi"]

# with open("contracts/CarbonMarketplace-address.json") as f:
#     addr_file = json.load(f)
# contract_address = addr_file["address"]

# contract = web3.eth.contract(address=contract_address, abi=abi)

# # Admin wallet
# admin_private_key = os.getenv("ADMIN_PRIVATE_KEY")
# if not admin_private_key:
#     raise Exception("ADMIN_PRIVATE_KEY not found in .env")

# admin_account = web3.eth.account.from_key(admin_private_key)
# admin_address = admin_account.address

# # ---------------- DB HELPERS ----------------
# def create_user(name, aadhar, pan, email, wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute(
#         "INSERT INTO users (name, aadhar, pan, email, wallet, balance) VALUES (?, ?, ?, ?, ?, 0)",
#         (name, aadhar, pan, email, wallet),
#     )
#     conn.commit()
#     conn.close()
#     return {"status": "success", "message": "User created successfully"}

# def get_users():
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT id, name, aadhar, pan, email, wallet, balance FROM users")
#     rows = c.fetchall()
#     conn.close()
#     return [
#         {"id": row[0], "name": row[1], "aadhar": row[2], "pan": row[3],
#          "email": row[4], "wallet": row[5], "balance": row[6]}
#         for row in rows
#     ]

# def get_balance(wallet):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT balance FROM users WHERE wallet=?", (wallet,))
#     row = c.fetchone()
#     conn.close()
#     return row[0] if row else None

# def update_balance(wallet, new_balance):
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("UPDATE users SET balance=? WHERE wallet=?", (new_balance, wallet))
#     conn.commit()
#     conn.close()

# # ---------------- SYNC WITH BLOCKCHAIN ----------------
# def sync_all_balances():
#     conn = sqlite3.connect(DB_PATH)
#     c = conn.cursor()
#     c.execute("SELECT wallet FROM users")
#     wallets = [row[0] for row in c.fetchall()]
#     conn.close()

#     for w in wallets:
#         onchain_balance = contract.functions.balances(w).call()
#         update_balance(w, onchain_balance)
#     return {"status": "success", "synced_wallets": len(wallets)}

# ---------------- ISSUE CREDITS ----------------
# def admin_issue_credits(user_wallet: str, credits: int):
#     current_balance = get_balance(user_wallet)
#     if current_balance is None:
#         raise Exception("User not found")

#     # prepare tx
#     nonce = web3.eth.get_transaction_count(admin_address)
#     tx = contract.functions.mint(user_wallet, credits).build_transaction({
#         "from": admin_address,
#         "nonce": nonce,
#         "gas": 200000,
#         "gasPrice": web3.eth.gas_price
#     })

#     # sign and send
#     signed_tx = web3.eth.account.sign_transaction(tx, private_key=admin_private_key)
#     tx_hash = web3.eth.send_raw_transaction(signed_tx.raw_transaction)
#     web3.eth.wait_for_transaction_receipt(tx_hash)

#     # update DB
#     new_balance = current_balance + credits
#     update_balance(user_wallet, new_balance)

#     return {
#         "status": "success",
#         "wallet": user_wallet,
#         "new_balance": new_balance,
#         "tx_hash": tx_hash.hex()
#     }



# import os
# import json
# import sqlite3
# import hashlib
# from web3 import Web3
# from eth_account import Account
# from dotenv import load_dotenv

# load_dotenv()

# # Paths & config
# RPC_URL = os.getenv("RPC_URL", "http://127.0.0.1:8545")
# CONTRACT_DIR = os.getenv("CONTRACT_DIR", "../frontend/contracts")
# CONTRACT_JSON = os.getenv("CONTRACT_JSON", "CarbonMarketplace.json")
# CONTRACT_ADDRESS_FILE = os.getenv("CONTRACT_ADDRESS_FILE", "CarbonMarketplace-address.json")
# DB = "backend.db"
# ADMIN_PRIVATE_KEY = os.getenv("ADMIN_PRIVATE_KEY")

# w3 = Web3(Web3.HTTPProvider(RPC_URL))
# if not w3.is_connected():
#     raise Exception(f"Cannot connect to RPC at {RPC_URL}")

# # load contract ABI + address
# contract_artifact_path = os.path.join(CONTRACT_DIR, CONTRACT_JSON)
# contract_addr_path = os.path.join(CONTRACT_DIR, CONTRACT_ADDRESS_FILE)

# if not os.path.exists(contract_artifact_path):
#     raise FileNotFoundError(f"ABI file not found: {contract_artifact_path}")
# if not os.path.exists(contract_addr_path):
#     raise FileNotFoundError(f"address file not found: {contract_addr_path}")

# with open(contract_artifact_path, "r") as f:
#     artifact = json.load(f)

# with open(contract_addr_path, "r") as f:
#     addr_file = json.load(f)

# ABI = artifact["abi"]
# CONTRACT_ADDRESS = addr_file["address"]
# contract = w3.eth.contract(address=Web3.to_checksum_address(CONTRACT_ADDRESS), abi=ABI)

# # admin account from private key
# if ADMIN_PRIVATE_KEY:
#     admin_acct = Account.from_key(ADMIN_PRIVATE_KEY)
#     ADMIN_ADDRESS = admin_acct.address
# else:
#     ADMIN_ADDRESS = None
#     admin_acct = None

# # ----------------- DB helpers -----------------
# def _conn():
#     return sqlite3.connect(DB)

# def init_db_if_needed():
#     # create tables if not exist (safe to call repeatedly)
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("""CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         aadhar TEXT UNIQUE NOT NULL,
#         pan TEXT UNIQUE NOT NULL,
#         email TEXT UNIQUE NOT NULL,
#         wallet TEXT UNIQUE NOT NULL,
#         private_key TEXT NOT NULL,
#         password_hash TEXT NOT NULL,
#         balance INTEGER DEFAULT 0
#     )""")
#     cur.execute("""CREATE TABLE IF NOT EXISTS listings (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         listing_id_onchain INTEGER,
#         seller_wallet TEXT NOT NULL,
#         credits INTEGER NOT NULL,
#         price INTEGER NOT NULL,
#         active INTEGER DEFAULT 1
#     )""")
#     cur.execute("""CREATE TABLE IF NOT EXISTS transactions (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         buyer_wallet TEXT NOT NULL,
#         seller_wallet TEXT NOT NULL,
#         credits INTEGER NOT NULL,
#         total_price INTEGER NOT NULL,
#         tx_hash TEXT,
#         timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
#     )""")
#     conn.commit()
#     conn.close()
    
    
    
    
    
    
    
    

# init_db_if_needed()

# # ----------------- utility -----------------
# def hash_password(password: str, salt: str) -> str:
#     # simple sha256(password + salt) for demo (OK for testing). Use bcrypt in prod.
#     h = hashlib.sha256()
#     h.update((password + salt).encode())
#     return h.hexdigest()

# def verify_aadhar(aadhar: str) -> bool:
#     return aadhar.isdigit() and len(aadhar) == 12

# def verify_pan(pan: str) -> bool:
#     # PAN form: 5 letters, 4 digits, 1 letter (example: ABCDE1234F)
#     import re
#     return bool(re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", pan.upper()))

# def verify_email(email: str) -> bool:
#     import re
#     return bool(re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email))

# # ----------------- user registration & login -----------------
# def register_user(name: str, aadhar: str, pan: str, email: str, password: str):
#     # validate
#     if not verify_aadhar(aadhar):
#         raise ValueError("Aadhar must be 12 digits")
#     if not verify_pan(pan):
#         raise ValueError("PAN must be 5 letters, 4 digits, 1 letter")
#     if not verify_email(email):
#         raise ValueError("Invalid email")

#     # create wallet
#     acct = Account.create()  # random account
#     wallet = acct.address
#     private_key_hex = acct.key.hex()

#     # hash password with a salt (use wallet address as salt)
#     pw_hash = hash_password(password, wallet)

#     # insert into DB
#     conn = _conn()
#     cur = conn.cursor()
#     try:
#         cur.execute("""
#             INSERT INTO users (name, aadhar, pan, email, wallet, private_key, password_hash, balance)
#             VALUES (?, ?, ?, ?, ?, ?, ?, 0)
#         """, (name, aadhar, pan, email, wallet, private_key_hex, pw_hash))
#         conn.commit()
#     except sqlite3.IntegrityError as e:
#         conn.close()
#         raise ValueError("User with same aadhar / pan / email already exists")
#     conn.close()
#     return {"wallet": wallet, "private_key": private_key_hex}

# def login_user(name: str, password: str):
#     # returns user row if ok
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("SELECT id, name, aadhar, pan, email, wallet, private_key, password_hash, balance FROM users WHERE name=?", (name,))
#     row = cur.fetchone()
#     conn.close()
#     if not row:
#         raise ValueError("User not found")
#     wallet = row[5]
#     stored_hash = row[7]
#     if hash_password(password, wallet) != stored_hash:
#         raise ValueError("Incorrect password")
#     # return basic profile + wallet (private_key included for testing)
#     return {
#         "id": row[0],
#         "name": row[1],
#         "aadhar": row[2],
#         "pan": row[3],
#         "email": row[4],
#         "wallet": row[5],
#         "private_key": row[6],
#         "balance": row[8]
#     }

# # ----------------- balances & sync -----------------
# def get_balance(wallet: str):
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("SELECT balance FROM users WHERE wallet=?", (wallet,))
#     r = cur.fetchone()
#     conn.close()
#     return r[0] if r else None

# def sync_balance_for_wallet(wallet: str):
#     # read on-chain balance and update DB
#     onchain = contract.functions.balances(wallet).call()
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("UPDATE users SET balance=? WHERE wallet=?", (onchain, wallet))
#     conn.commit()
#     conn.close()
#     return onchain

# def sync_all_balances():
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("SELECT wallet FROM users")
#     wallets = [r[0] for r in cur.fetchall()]
#     conn.close()
#     synced = 0
#     for w in wallets:
#         try:
#             sync_balance_for_wallet(w)
#             synced += 1
#         except Exception:
#             pass
#     return {"status": "success", "synced_wallets": synced}

# # ----------------- admin issue credits -----------------
# def admin_issue_credits(user_wallet: str, credits: int):
#     if not ADMIN_PRIVATE_KEY:
#         raise Exception("ADMIN_PRIVATE_KEY not set in .env")

#     # ensure the on-chain admin (contract.admin()) matches ADMIN_ADDRESS
#     try:
#         onchain_admin = contract.functions.admin().call()
#         caller = Account.from_key(ADMIN_PRIVATE_KEY).address
#         if Web3.to_checksum_address(onchain_admin) != Web3.to_checksum_address(caller):
#             raise Exception("Provided ADMIN_PRIVATE_KEY does not match contract admin")
#     except Exception as e:
#         raise Exception(f"Admin check failed: {e}")

#     nonce = w3.eth.get_transaction_count(caller)
#     tx = contract.functions.issueCredits(user_wallet, credits).build_transaction({
#         "from": caller,
#         "nonce": nonce,
#         "gas": 200000,
#         "gasPrice": w3.to_wei("1", "gwei"),
#     })
#     signed = w3.eth.account.sign_transaction(tx, ADMIN_PRIVATE_KEY)
#     tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
#     receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

#     # sync DB balance for user
#     new_balance = contract.functions.balances(user_wallet).call()
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("UPDATE users SET balance=? WHERE wallet=?", (new_balance, user_wallet))
#     conn.commit()
#     conn.close()

#     return {"tx_hash": tx_hash.hex(), "new_balance": new_balance}

# # ----------------- listing & buying -----------------
# def list_credits(seller_wallet: str, seller_private_key: str, credits: int, price_wei: int):
#     # verify private key matches wallet
#     acct = Account.from_key(seller_private_key)
#     if acct.address.lower() != seller_wallet.lower():
#         raise ValueError("seller private key does not match wallet")

#     # build tx
#     nonce = w3.eth.get_transaction_count(acct.address)
#     tx = contract.functions.listCredits(credits, price_wei).build_transaction({
#         "from": acct.address,
#         "nonce": nonce,
#         "gas": 400000,
#         "gasPrice": w3.to_wei("1", "gwei")
#     })
#     signed = w3.eth.account.sign_transaction(tx, seller_private_key)
#     tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
#     receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

#     # find listingId (last index)
#     listing_count = contract.functions.getListingsCount().call()
#     listing_id = listing_count - 1

#     # update DB: store onchain listing id and seller details
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("INSERT INTO listings (listing_id_onchain, seller_wallet, credits, price, active) VALUES (?, ?, ?, ?, 1)",
#                 (listing_id, seller_wallet, credits, price_wei))
#     conn.commit()
#     conn.close()

#     # sync seller balance with on-chain
#     sync_balance_for_wallet(seller_wallet)

#     return {"tx_hash": tx_hash.hex(), "listing_id": listing_id}

# def buy_from_listing(buyer_wallet: str, buyer_private_key: str, listing_id: int, credits: int):
#     acct = Account.from_key(buyer_private_key)
#     if acct.address.lower() != buyer_wallet.lower():
#         raise ValueError("buyer private key does not match wallet")

#     # get listing details on-chain
#     seller, available, price_per_credit, active = contract.functions.getListing(listing_id).call()
#     if not active:
#         raise ValueError("Listing inactive")
#     if credits > available:
#         raise ValueError("Not enough credits in listing")

#     total_price = price_per_credit * credits
#     nonce = w3.eth.get_transaction_count(acct.address)
#     tx = contract.functions.buy(listing_id, credits).build_transaction({
#         "from": acct.address,
#         "value": total_price,
#         "nonce": nonce,
#         "gas": 500000,
#         "gasPrice": w3.to_wei("1", "gwei")
#     })
#     signed = w3.eth.account.sign_transaction(tx, buyer_private_key)
#     tx_hash = w3.eth.send_raw_transaction(signed.rawTransaction)
#     receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

#     # Update DB: record transaction and sync balances
#     conn = _conn()
#     cur = conn.cursor()
#     cur.execute("INSERT INTO transactions (buyer_wallet, seller_wallet, credits, total_price, tx_hash) VALUES (?, ?, ?, ?, ?)",
#                 (buyer_wallet, seller, credits, total_price, tx_hash.hex()))
#     # mark listing inactive or adjust credits in DB row
#     cur.execute("SELECT id, credits FROM listings WHERE listing_id_onchain=?", (listing_id,))
#     row = cur.fetchone()
#     if row:
#         row_id, db_credits = row
#         new_db_credits = db_credits - credits
#         if new_db_credits <= 0:
#             cur.execute("UPDATE listings SET credits=?, active=0 WHERE id=?", (0, row_id))
#         else:
#             cur.execute("UPDATE listings SET credits=? WHERE id=?", (new_db_credits, row_id))
#     conn.commit()
#     conn.close()

#     # sync balances
#     sync_balance_for_wallet(buyer_wallet)
#     sync_balance_for_wallet(seller)

#     return {"tx_hash": tx_hash.hex(), "total_price": total_price}


import os
import json
import sqlite3
import hashlib
from web3 import Web3
from eth_account import Account
from dotenv import load_dotenv

# ----------------- Load environment -----------------
load_dotenv()

# ----------------- Config -----------------
RPC_URL = os.getenv("RPC_URL", "http://127.0.0.1:8545")
CONTRACT_DIR = os.getenv("CONTRACT_DIR", "../frontend/contracts")
CONTRACT_JSON = os.getenv("CONTRACT_JSON", "CarbonMarketplace.json")
CONTRACT_ADDRESS_FILE = os.getenv("CONTRACT_ADDRESS_FILE", "CarbonMarketplace-address.json")
DB = "backend.db"
ADMIN_PRIVATE_KEY = os.getenv("ADMIN_PRIVATE_KEY")

# ----------------- Web3 connection -----------------
w3 = Web3(Web3.HTTPProvider(RPC_URL))
if not w3.is_connected():
    raise Exception(f"Cannot connect to RPC at {RPC_URL}")

# ----------------- Load contract -----------------
contract_artifact_path = os.path.join(CONTRACT_DIR, CONTRACT_JSON)
contract_addr_path = os.path.join(CONTRACT_DIR, CONTRACT_ADDRESS_FILE)

if not os.path.exists(contract_artifact_path):
    raise FileNotFoundError(f"ABI file not found: {contract_artifact_path}")
if not os.path.exists(contract_addr_path):
    raise FileNotFoundError(f"Address file not found: {contract_addr_path}")

with open(contract_artifact_path, "r") as f:
    artifact = json.load(f)

with open(contract_addr_path, "r") as f:
    addr_file = json.load(f)

ABI = artifact["abi"]
CONTRACT_ADDRESS = addr_file["address"]
contract = w3.eth.contract(address=Web3.to_checksum_address(CONTRACT_ADDRESS), abi=ABI)

# ----------------- Admin setup -----------------
if ADMIN_PRIVATE_KEY:
    admin_acct = Account.from_key(ADMIN_PRIVATE_KEY)
    ADMIN_ADDRESS = admin_acct.address
else:
    ADMIN_ADDRESS = None
    admin_acct = None

# ==========================================================
# ====================== DATABASE ==========================
# ==========================================================

def _conn():
    return sqlite3.connect(DB)

def init_db_if_needed():
    """Create tables if they don’t exist (safe to call repeatedly)."""
    conn = _conn()
    cur = conn.cursor()

    cur.execute("""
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

    cur.execute("""
        CREATE TABLE IF NOT EXISTS listings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            listing_id_onchain INTEGER,
            seller_wallet TEXT NOT NULL,
            credits INTEGER NOT NULL,
            price INTEGER NOT NULL,
            active INTEGER DEFAULT 1
        )
    """)

    cur.execute("""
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

# ---------- Safe DB initialization with corruption handling ----------
try:
    init_db_if_needed()
except sqlite3.DatabaseError as e:
    print(f"[WARN] Database seems corrupted: {e}")
    backup_path = DB + ".corrupt"
    if os.path.exists(DB):
        os.rename(DB, backup_path)
        print(f"[INFO] Renamed corrupted DB to {backup_path}")
    print("[INFO] Creating a fresh new database...")
    init_db_if_needed()

# ==========================================================
# ===================== UTILITIES ==========================
# ==========================================================

def hash_password(password: str, salt: str) -> str:
    """Simple SHA256(password + salt) hash for demo purposes."""
    h = hashlib.sha256()
    h.update((password + salt).encode())
    return h.hexdigest()

def verify_aadhar(aadhar: str) -> bool:
    return aadhar.isdigit() and len(aadhar) == 12

def verify_pan(pan: str) -> bool:
    import re
    return bool(re.fullmatch(r"[A-Z]{5}[0-9]{4}[A-Z]", pan.upper()))

def verify_email(email: str) -> bool:
    import re
    return bool(re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email))

# ==========================================================
# ================= USER MANAGEMENT ========================
# ==========================================================

def register_user(name: str, aadhar: str, pan: str, email: str, password: str):
    """Register a new user and generate wallet."""
    if not verify_aadhar(aadhar):
        raise ValueError("Aadhar must be 12 digits")
    if not verify_pan(pan):
        raise ValueError("PAN must be 5 letters, 4 digits, 1 letter")
    if not verify_email(email):
        raise ValueError("Invalid email format")

    acct = Account.create()
    wallet = acct.address
    private_key_hex = acct.key.hex()
    pw_hash = hash_password(password, wallet)

    conn = _conn()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO users (name, aadhar, pan, email, wallet, private_key, password_hash, balance)
            VALUES (?, ?, ?, ?, ?, ?, ?, 0)
        """, (name, aadhar, pan, email, wallet, private_key_hex, pw_hash))
        conn.commit()
    except sqlite3.IntegrityError:
        conn.close()
        raise ValueError("User with same Aadhar / PAN / Email already exists")
    conn.close()

    return {"wallet": wallet, "private_key": private_key_hex}

def login_user(name: str, password: str):
    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, name, aadhar, pan, email, wallet, private_key, password_hash, balance
        FROM users WHERE name=?
    """, (name,))
    row = cur.fetchone()
    conn.close()

    if not row:
        raise ValueError("User not found")

    wallet = row[5]
    stored_hash = row[7]

    if hash_password(password, wallet) != stored_hash:
        raise ValueError("Incorrect password")

    return {
        "id": row[0],
        "name": row[1],
        "aadhar": row[2],
        "pan": row[3],
        "email": row[4],
        "wallet": row[5],
        "private_key": row[6],
        "balance": row[8],
    }

# ==========================================================
# ================== BALANCES & SYNC =======================
# ==========================================================

def get_balance(wallet: str):
    conn = _conn()
    cur = conn.cursor()
    cur.execute("SELECT balance FROM users WHERE wallet=?", (wallet,))
    r = cur.fetchone()
    conn.close()
    return r[0] if r else None

def sync_balance_for_wallet(wallet: str):
    """Read on-chain balance and update DB."""
    onchain = contract.functions.balances(wallet).call()
    conn = _conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET balance=? WHERE wallet=?", (onchain, wallet))
    conn.commit()
    conn.close()
    return onchain

def sync_all_balances():
    conn = _conn()
    cur = conn.cursor()
    cur.execute("SELECT wallet FROM users")
    wallets = [r[0] for r in cur.fetchall()]
    conn.close()

    synced = 0
    for w in wallets:
        try:
            sync_balance_for_wallet(w)
            synced += 1
        except Exception:
            pass
    return {"status": "success", "synced_wallets": synced}

# ==========================================================
# ================== ADMIN FUNCTIONS =======================
# ==========================================================

def admin_issue_credits(user_wallet: str, credits: int):
    if not ADMIN_PRIVATE_KEY:
        raise Exception("ADMIN_PRIVATE_KEY not set in .env")

    try:
        onchain_admin = contract.functions.admin().call()
        caller = Account.from_key(ADMIN_PRIVATE_KEY).address
        if Web3.to_checksum_address(onchain_admin) != Web3.to_checksum_address(caller):
            raise Exception("Provided ADMIN_PRIVATE_KEY does not match contract admin")
    except Exception as e:
        raise Exception(f"Admin check failed: {e}")

    nonce = w3.eth.get_transaction_count(caller)
    tx = contract.functions.issueCredits(user_wallet, credits).build_transaction({
        "from": caller,
        "nonce": nonce,
        "gas": 200000,
        "gasPrice": w3.to_wei("1", "gwei"),
    })
    signed = w3.eth.account.sign_transaction(tx, ADMIN_PRIVATE_KEY)

    # ✅ FIXED LINE
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)

    w3.eth.wait_for_transaction_receipt(tx_hash)

    new_balance = contract.functions.balances(user_wallet).call()
    conn = _conn()
    cur = conn.cursor()
    cur.execute("UPDATE users SET balance=? WHERE wallet=?", (new_balance, user_wallet))
    conn.commit()
    conn.close()

    return {"tx_hash": tx_hash.hex(), "new_balance": new_balance}

# ==========================================================
# ================== MARKETPLACE ===========================
# ==========================================================

def list_credits(seller_wallet: str, seller_private_key: str, credits: int, price_wei: int):
    acct = Account.from_key(seller_private_key)
    if acct.address.lower() != seller_wallet.lower():
        raise ValueError("Seller private key does not match wallet")

    nonce = w3.eth.get_transaction_count(acct.address)
    tx = contract.functions.listCredits(credits, price_wei).build_transaction({
        "from": acct.address,
        "nonce": nonce,
        "gas": 400000,
        "gasPrice": w3.to_wei("1", "gwei")
    })
    signed = w3.eth.account.sign_transaction(tx, seller_private_key)

    # ✅ FIXED LINE
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)

    w3.eth.wait_for_transaction_receipt(tx_hash)

    listing_count = contract.functions.getListingsCount().call()
    listing_id = listing_count - 1

    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO listings (listing_id_onchain, seller_wallet, credits, price, active)
        VALUES (?, ?, ?, ?, 1)
    """, (listing_id, seller_wallet, credits, price_wei))
    conn.commit()
    conn.close()

    sync_balance_for_wallet(seller_wallet)

    return {"tx_hash": tx_hash.hex(), "listing_id": listing_id}

def buy_from_listing(buyer_wallet: str, buyer_private_key: str, listing_id: int, credits: int):
    acct = Account.from_key(buyer_private_key)
    if acct.address.lower() != buyer_wallet.lower():
        raise ValueError("Buyer private key does not match wallet")

    seller, available, price_per_credit, active = contract.functions.getListing(listing_id).call()
    if not active:
        raise ValueError("Listing inactive")
    if credits > available:
        raise ValueError("Not enough credits in listing")

    total_price = price_per_credit * credits
    nonce = w3.eth.get_transaction_count(acct.address)
    tx = contract.functions.buy(listing_id, credits).build_transaction({
        "from": acct.address,
        "value": total_price,
        "nonce": nonce,
        "gas": 500000,
        "gasPrice": w3.to_wei("1", "gwei")
    })
    signed = w3.eth.account.sign_transaction(tx, buyer_private_key)

    # ✅ FIXED LINE
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)

    w3.eth.wait_for_transaction_receipt(tx_hash)

    conn = _conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO transactions (buyer_wallet, seller_wallet, credits, total_price, tx_hash)
        VALUES (?, ?, ?, ?, ?)
    """, (buyer_wallet, seller, credits, total_price, tx_hash.hex()))

    cur.execute("SELECT id, credits FROM listings WHERE listing_id_onchain=?", (listing_id,))
    row = cur.fetchone()
    if row:
        row_id, db_credits = row
        new_db_credits = db_credits - credits
        if new_db_credits <= 0:
            cur.execute("UPDATE listings SET credits=?, active=0 WHERE id=?", (0, row_id))
        else:
            cur.execute("UPDATE listings SET credits=? WHERE id=?", (new_db_credits, row_id))

    conn.commit()
    conn.close()

    sync_balance_for_wallet(buyer_wallet)
    sync_balance_for_wallet(seller)

    return {"tx_hash": tx_hash.hex(), "total_price": total_price}
