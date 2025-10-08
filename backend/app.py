# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# import sqlite3
# import blockchain

# app = FastAPI()

# DB_PATH = "backend.db"

# # ---------- Pydantic Models ----------

# class SellRequest(BaseModel):
#     user_address: str
#     credits: int
#     price_per_wei: int

# class BuyRequest(BaseModel):
#     buyer_address: str
#     listing_id: int
#     credits: int

# # ---------- API Routes ----------

# @app.post("/trade/sell")
# def sell(req: SellRequest):
#     try:
#         listing_id = blockchain.sell_credits(req.user_address, req.credits, req.price_per_wei)
#         return {"status": "success", "listing_id": listing_id}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.post("/trade/buy")
# def buy(req: BuyRequest):
#     try:
#         blockchain.buy_credits(req.buyer_address, req.listing_id, req.credits)
#         return {"status": "success"}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.get("/trade/listings")
# def listings():
#     return blockchain.get_all_listings()

# @app.get("/users/{wallet}/balance")
# def get_balance(wallet: str):
#     balance = blockchain.get_balance(wallet)
#     if balance is not None:
#         return {"wallet": wallet, "balance": balance}
#     else:
#         raise HTTPException(status_code=404, detail="User not found")





# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from web3 import Web3
# import blockchain

# app = FastAPI()

# # ----------------- Models -----------------
# class RegisterRequest(BaseModel):
#     name: str
#     aadhar: str
#     pan: str
#     email: str
#     password: str  # optional

# class SellRequest(BaseModel):
#     user_address: str
#     credits: int
#     price_per_wei: int

# class BuyRequest(BaseModel):
#     buyer_address: str
#     listing_id: int
#     credits: int

# class AdminIssueRequest(BaseModel):
#     user_wallet: str
#     credits: int

# # ----------------- Routes -----------------
# @app.post("/register")
# def register(req: RegisterRequest):
#     account = Web3().eth.account.create()
#     wallet_address = account.address
#     private_key = account.key.hex()  # <-- Web3.py v6

#     blockchain.create_user(req.name, req.aadhar, req.pan, req.email, wallet_address)
#     return {"wallet": wallet_address, "private_key": private_key}

# @app.post("/trade/sell")
# def sell(req: SellRequest):
#     try:
#         listing_id = blockchain.sell_credits(req.user_address, req.credits, req.price_per_wei)
#         return {"status": "success", "listing_id": listing_id}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.post("/trade/buy")
# def buy(req: BuyRequest):
#     try:
#         blockchain.buy_credits(req.buyer_address, req.listing_id, req.credits)
#         return {"status": "success"}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.post("/admin/issue-credits")
# def admin_issue(req: AdminIssueRequest):
#     try:
#         blockchain.admin_issue_credits(req.user_wallet, req.credits)
#         return {"status": "success"}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.get("/trade/listings")
# def listings():
#     return blockchain.get_all_listings()

# @app.get("/users/{wallet}/balance")
# def get_balance(wallet: str):
#     balance = blockchain.get_balance(wallet)
#     if balance is not None:
#         return {"wallet": wallet, "balance": balance}
#     else:
#         raise HTTPException(status_code=404, detail="User not found")



# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from web3 import Web3
# import blockchain

# app = FastAPI()

# # ----------------- Models -----------------
# class RegisterRequest(BaseModel):
#     name: str
#     aadhar: str
#     pan: str
#     email: str
#     password: str  # optional


# class SellRequest(BaseModel):
#     user_address: str
#     credits: int
#     price_per_wei: int


# class BuyRequest(BaseModel):
#     buyer_address: str
#     credits: int
#     price_per_wei: int


# class AdminIssueRequest(BaseModel):
#     user_wallet: str
#     credits: int


# # ----------------- Routes -----------------
# @app.post("/register")
# def register(req: RegisterRequest):
#     account = Web3().eth.account.create()
#     wallet_address = account.address
#     private_key = account.key.hex()  # <-- Web3.py v6

#     blockchain.create_user(req.name, req.aadhar, req.pan, req.email, wallet_address)
#     return {"wallet": wallet_address, "private_key": private_key}


# @app.post("/trade/sell")
# def sell(req: SellRequest):
#     try:
#         tx_hash = blockchain.trade_sell(req.user_address, req.credits, req.price_per_wei)
#         return {"status": "success", "tx_hash": tx_hash}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))


# @app.post("/trade/buy")
# def buy(req: BuyRequest):
#     try:
#         tx_hash = blockchain.trade_buy(req.buyer_address, req.credits, req.price_per_wei)
#         return {"status": "success", "tx_hash": tx_hash}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))


# @app.post("/admin/issue-credits")
# def admin_issue(req: AdminIssueRequest):
#     try:
#         tx_hash = blockchain.admin_issue_credits(req.user_wallet, req.credits)
#         return {"status": "success", "tx_hash": tx_hash}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))


# @app.get("/users/{wallet}/balance")
# def get_balance(wallet: str):
#     try:
#         balance = blockchain.get_balance(wallet)
#         return {"wallet": wallet, "balance": balance}
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))

# @app.on_event("startup")
# def startup_event():
#     print("🔄 Syncing balances with blockchain...")
#     result = blockchain.sync_all_balances()
#     print("✅ Sync complete:", result)
    
# @app.post("/admin/issue-credits")
# def admin_issue(req: AdminIssueRequest):
#     try:
#         result = blockchain.admin_issue_credits(req.user_wallet, req.credits)
#         return result
#     except Exception as e:
#         raise HTTPException(status_code=400, detail=str(e))


# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import blockchain
from blockchain import (
    register_user, login_user, admin_issue_credits,
    list_credits, buy_from_listing, get_balance, sync_all_balances
)

# ---------- App Initialization ----------
app = FastAPI(title="Carbon Credit Trading API")

# ---------- Models ----------
class RegisterRequest(BaseModel):
    name: str
    aadhar: str
    pan: str
    email: str
    password: str

class LoginRequest(BaseModel):
    name: str
    password: str

class AdminIssueRequest(BaseModel):
    wallet: str
    credits: int

class ListRequest(BaseModel):
    seller_wallet: str
    seller_private_key: str
    credits: int
    price_wei: int

class BuyRequestModel(BaseModel):
    buyer_wallet: str
    buyer_private_key: str
    listing_id: int
    credits: int

# ---------- Routes ----------
@app.post("/register")
def register(req: RegisterRequest):
    try:
        result = register_user(req.name, req.aadhar, req.pan, req.email, req.password)
        return {"status": "success", **result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")

@app.post("/login")
def login(req: LoginRequest):
    try:
        user = login_user(req.name, req.password)
        return {"status": "success", **user}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Server error: {str(e)}")

@app.post("/admin/issue-credits")
def issue_credits(req: AdminIssueRequest):
    try:
        return admin_issue_credits(req.wallet, req.credits)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/list")
def create_listing(req: ListRequest):
    try:
        return list_credits(req.seller_wallet, req.seller_private_key, req.credits, req.price_wei)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/buy")
def buy(req: BuyRequestModel):
    try:
        return buy_from_listing(req.buyer_wallet, req.buyer_private_key, req.listing_id, req.credits)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/balance/{wallet}")
def balance(wallet: str):
    try:
        b = get_balance(wallet)
        if b is None:
            raise HTTPException(status_code=404, detail="Wallet not found")
        return {"wallet": wallet, "balance": b}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/sync")
def sync():
    try:
        return sync_all_balances()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/")
def root():
    return {"message": "✅ Carbon Marketplace backend is running. Visit /docs for API UI."}
