from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Any, Dict, List, Optional

app = FastAPI(
    title="Smart Expense Tracker API",
    description="API for tracking personal expenses with category summaries.",
    version="1.0.0",
)


class Expense(BaseModel):
    id: str
    title: str
    amount: float
    category: str
    date: str


expenses_db: Dict[str, Dict[str, Any]] = {}


def _normalize_expense(expense: Expense | Dict[str, Any]) -> Dict[str, Any]:
    if isinstance(expense, Expense):
        return expense.model_dump()
    return dict(expense)


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense: Expense):
    expense_data = _normalize_expense(expense)
    if expense_data["id"] in expenses_db:
        raise HTTPException(status_code=400, detail="Expense with this ID already exists.")

    expenses_db[expense_data["id"]] = expense_data
    return expense_data


@app.get("/expenses", response_model=List[Expense])
def view_expenses(
    category: Optional[str] = Query(None, description="Filter expenses by category"),
    search: Optional[str] = Query(None, description="Search expenses by title or category"),
):
    filtered_expenses = list(expenses_db.values())

    if category is not None:
        query_category = category.strip().lower()
        filtered_expenses = [
            expense
            for expense in filtered_expenses
            if str(expense.get("category", "")).strip().lower() == query_category
        ]

    if search is not None:
        search_term = search.strip().lower()
        filtered_expenses = [
            expense
            for expense in filtered_expenses
            if search_term in str(expense.get("title", "")).lower()
            or search_term in str(expense.get("category", "")).lower()
        ]

    return filtered_expenses


@app.get("/expenses/summary")
def get_summary():
    total_overall = 0.0
    total_by_category: Dict[str, float] = {}

    for expense in expenses_db.values():
        amount = float(expense.get("amount", 0))
        total_overall += amount

        category = str(expense.get("category", "")).strip().lower()
        total_by_category[category] = total_by_category.get(category, 0.0) + amount

    return {
        "total_overall": round(total_overall, 2),
        "total_by_category": {category: round(amount, 2) for category, amount in sorted(total_by_category.items())},
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: str):
    if expense_id not in expenses_db:
        raise HTTPException(status_code=404, detail="Expense not found.")

    del expenses_db[expense_id]
    return {"message": f"Expense '{expense_id}' successfully deleted."}
