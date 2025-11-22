from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# --- In-Memory Database ---
bank_balance = {
    "Alice": {"pin": "1234", "balance": 1000.00},
    "Bob": {"pin": "5678", "balance": 500.00},
    "Charlie": {"pin": "9012", "balance": 200.00},
}

# --- Pydantic Models ---
class DepositRequest(BaseModel):
    user_name: str
    amount: float = Field(gt=0, description="Amount must be greater than zero")

class AuthRequest(BaseModel):
    name: str
    pin_number: str

class TransferRequest(BaseModel):
    sender_name: str
    receipents_name: str
    amount: float = Field(gt=0, description="Amount must be greater than zero")

# --- FastAPI Application ---
app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI Banking System"}

@app.post("/deposit")
def deposit(request: DepositRequest):
    """
    Accepts a user's name and a deposit amount.
    Updates the user's balance and returns the new balance.
    """
    if request.user_name not in bank_balance:
        raise HTTPException(status_code=404, detail="User not found")

    bank_balance[request.user_name]["balance"] += request.amount
    new_balance = bank_balance[request.user_name]["balance"]

    return {
        "message": f"Deposit successful. {request.user_name}'s new balance is ${new_balance:,.2f}",
        "new_balance": new_balance,
    }

@app.post("/authenticate")
def authenticate(request: AuthRequest):
    """
    Authenticates a user based on their name and PIN.
    Returns the user's name and current balance on success.
    """
    user = bank_balance.get(request.name)
    if not user or user["pin"] != request.pin_number:
        raise HTTPException(
            status_code=401,
            detail="Unauthorized: Invalid name or PIN number",
        )

    return {
        "message": "Authentication successful",
        "user_name": request.name,
        "bank_balance": user["balance"],
    }

@app.post("/bank-transfer")
def bank_transfer(request: TransferRequest):
    """
    Transfers an amount from a sender to a recipient.
    Checks for sufficient funds before completing the transfer.
    """
    sender = bank_balance.get(request.sender_name)
    recipient = bank_balance.get(request.receipents_name)

    if not sender:
        raise HTTPException(status_code=404, detail=f"Sender '{request.sender_name}' not found")
    if not recipient:
        raise HTTPException(status_code=404, detail=f"Recipient '{request.receipents_name}' not found")

    if sender["balance"] < request.amount:
        raise HTTPException(
            status_code=400,
            detail="Insufficient funds for transfer",
        )

    # Perform the transfer
    sender["balance"] -= request.amount
    recipient["balance"] += request.amount

    return {
        "message": f"Transfer of ${request.amount:,.2f} from {request.sender_name} to {request.receipents_name} successful.",
        "sender_new_balance": sender["balance"],
        "recipient_new_balance": recipient["balance"],
    }