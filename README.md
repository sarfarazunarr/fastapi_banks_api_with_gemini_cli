FastAPI Banking System Project Specification


| Role | Name |
| --- | --- |
| Manager/CEO | Sarfaraz Unar (00149474) |
| Developer | GEMINI CLI |

----


This document outlines the setup, and functional requirements for a simple in-memory banking service built using FastAPI, as requested by the project details.

Environment and Setup Instructions
--------------------------------------

This project uses `uv` for environment management and `uvicorn` as the ASGI server.

### Command

Purpose

`uv venv`

Create a virtual environment.

`uv pip install fastapi uvicorn pydantic`

Install necessary dependencies.

`uv run uvicorn main:app --reload`

Start the development server.

### Access Points

Base URL: http://localhost:8000

Documentation (OpenAPI/Swagger UI): http://localhost:8000/docs

Application Structure (`main.py`)
--------------------------------------

The application is contained in a single file, `main.py`, which includes the FastAPI setup, in-memory data, Pydantic models, and all required endpoint logic.

### Initial Account State (In-Memory Database)

The application starts with the following accounts. This state will be modified by the deposit and transfer endpoints.

| Name | PIN Number | Initial Balance |
| --- | --- | --- |
| Alice | 1234 | 1000.00 |
| Bob | 5678 | 500.00 |
| Charlie | 9012 | 200.00 |

### Pydantic Request Models

Endpoint | Model Name | Required Fields
---------|------------|---------------
/deposit | DepositRequest | user_name (str), amount (float, > 0)
/authenticate | AuthRequest | name (str), pin_number (str)
/bank-transfer | TransferRequest | sender_name (str), receipents_name (str), amount (float, > 0)

### Endpoint Implementation Details

#### /deposit (POST)

Functionality:

* Accepts user_name and amount.
* Updates the bank_balance by adding the deposited amount.
* Returns a success message and the new balance.

#### /authenticate (POST)

Functionality (HOMEWORK Requirement):

* Accepts the user's name and pin_number.
* Validates the credentials against the in-memory database.
* On success, returns a message, the user's name, and their current bank_balance.
* On failure, returns a 401 Unauthorized error.

#### /bank-transfer (POST)

Functionality (HOMEWORK Requirement):

* Accepts sender_name, receipents_name, and amount.
* Checks if the sender has sufficient funds.
* If funds are sufficient, the amount is deducted from the sender's balance.
* The amount is immediately added to the receiver's balance.
* Returns a success message with both the sender's and receiver's new balances.

#### Post-Transfer Workflow (Verification)

As specified in the prompt: "After bank-transfer hit the authenticate with route again with the name of the person to whom you have transfered the amount."

This is a manual verification step the user must perform in the /docs interface to confirm the transfer was successful:

Call /bank-transfer (e.g., Alice sends $100 to Bob).

Call /authenticate using Bob's name ("Bob") and pin_number ("5678").

The response from /authenticate should show Bob's bank_balance has increased by $100.
