#This project was purely for learning fastAPI only and is not perfect to be used without any improvements
# Expenditure Splitter API

A backend API for splitting shared expenses within a group (trips, roommates, hostel friends). Create users and groups, record who paid for what, and see how much each person owes or is owed.

Built with FastAPI and SQLAlchemy as a learning project.

## Features

- Create and look up users
- Create groups with multiple members (many-to-many between users and groups)
- Add expenses to a group, paid by one of its members
- Calculate each member's balance, with every expense split equally
- Input validation (valid emails, positive amounts) and clear error responses
- Data stored in SQLite, so it survives restarts
- Interactive API docs generated automatically

## Tech stack

- Python 3.14
- FastAPI
- SQLAlchemy 2.0 (SQLite)
- Pydantic

## Project structure

```
expenditure-splitter/
├── app/
│   ├── __init__.py
│   ├── main.py        # routes
│   ├── schemas.py     # Pydantic models (request and response shapes)
│   ├── models.py      # SQLAlchemy models (database tables)
│   └── database.py    # engine, session, get_db dependency
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPO.git
cd YOUR-REPO
```

### 2. Create and activate a virtual environment

Git Bash:

```bash
py -m venv venv
source venv/Scripts/activate
```

PowerShell:

```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the server

Run this from the project root (not from inside `app/`):

```bash
fastapi dev app/main.py
```

The SQLite database file `expense_splitter.db` is created automatically on first run.

Open the interactive docs at **http://127.0.0.1:8000/docs**.

## API endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/users` | Create a user |
| GET | `/users` | List all users |
| GET | `/users/{user_id}` | Get one user |
| POST | `/groups` | Create a group with member ids |
| GET | `/groups` | List all groups |
| GET | `/groups/{group_id}` | Get one group |
| POST | `/groups/{group_id}/expenses` | Add an expense to a group |
| GET | `/groups/{group_id}/expenses` | List a group's expenses |
| GET | `/groups/{group_id}/balances` | Show what each member paid, their share and balance |

### Example

Create two users, then a group:

```bash
curl -X POST http://127.0.0.1:8000/users \
  -H "Content-Type: application/json" \
  -d '{"name": "Ram", "email": "ram@example.com"}'

curl -X POST http://127.0.0.1:8000/groups \
  -H "Content-Type: application/json" \
  -d '{"name": "Pokhara Trip", "member_ids": [1, 2]}'
```

Add an expense paid by user 1:

```bash
curl -X POST http://127.0.0.1:8000/groups/1/expenses \
  -H "Content-Type: application/json" \
  -d '{"description": "Hotel", "amount": 3000, "paid_by": 1}'
```

Get balances:

```bash
curl http://127.0.0.1:8000/groups/1/balances
```

A positive balance means the group owes that person money. A negative balance means they owe the group. All balances in a group add up to zero.

### Error responses

| Status | When |
|---|---|
| 400 | The payer is not a member of the group |
| 404 | A user, group or group member does not exist |
| 422 | Invalid input, such as a malformed email or an amount of zero or less |

## How balances are calculated

```
share   = total of all expenses in the group / number of members
balance = amount the member paid - share
```

Example: Ram pays 3000 and Sita pays 600 in a group of three (Ram, Sita, Hari). Each share is 1200, so Ram is owed 1800, Sita owes 600, and Hari owes 1200.

## Known limitations

- Expenses are always split equally among all members.
- Creating two users with the same email returns a 500 error instead of a clean 400.
- No authentication yet, so anyone can read or change any group.
- Amounts are stored as floats, which can introduce small rounding errors. A production app would store money in whole units (such as cents or paisa).
- There are no automated tests.

## Possible next steps

- Settle-up calculation (the fewest payments needed to clear all debts)
- Login with password hashing and JWT, with group data limited to its members
- Tests with `pytest` and `TestClient`
- A simple frontend using `fetch`
- Deployment with a hosted PostgreSQL database
