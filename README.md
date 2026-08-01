# Smart Expense Tracker API

A lightweight REST API built with FastAPI to manage personal expenses, filter them by category, calculate totals, and delete entries.

## Installation
Run the following command to install the required dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server
Start the API locally with:

```bash
python run_server.py
```

The API will be available at the selected local port (typically 8001) for Swagger UI. You can also override the port with:

```bash
python run_server.py 8002
```

## Run the Tests
Run the test suite with:

```bash
pytest -q
```

## API Endpoints
- POST /expenses — add a new expense
- GET /expenses — list all expenses or filter by category
- GET /expenses/summary — view overall and per-category totals
- DELETE /expenses/{expense_id} — delete an expense
