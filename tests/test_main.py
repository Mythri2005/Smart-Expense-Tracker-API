from fastapi.testclient import TestClient
from src.main import app, expenses_db

client = TestClient(app)


def setup_function():
    expenses_db.clear()


def test_add_and_get_expense():
    payload = {
        "id": "1",
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food",
        "date": "2026-03-30",
    }

    res = client.post("/expenses", json=payload)
    assert res.status_code == 201
    assert res.json()["title"] == "Groceries"

    res_get = client.get("/expenses")
    assert res_get.status_code == 200
    assert len(res_get.json()) == 1


def test_filter_by_category():
    expenses_db["1"] = {"id": "1", "title": "Coffee", "amount": 5.0, "category": "Food", "date": "2026-03-30"}
    expenses_db["2"] = {"id": "2", "title": "Bus", "amount": 2.5, "category": "Travel", "date": "2026-03-31"}

    res = client.get("/expenses?category=Food")
    assert res.status_code == 200
    assert len(res.json()) == 1
    assert res.json()[0]["category"] == "Food"


def test_summary():
    expenses_db["1"] = {"id": "1", "title": "Coffee", "amount": 10.0, "category": "Food", "date": "2026-03-30"}
    expenses_db["2"] = {"id": "2", "title": "Lunch", "amount": 20.0, "category": "Food", "date": "2026-03-30"}

    res = client.get("/expenses/summary")
    assert res.status_code == 200
    data = res.json()
    assert data["total_overall"] == 30.0
    assert data["total_by_category"]["food"] == 30.0


def test_search_expenses():
    expenses_db["1"] = {"id": "1", "title": "Coffee", "amount": 5.0, "category": "Food", "date": "2026-03-30"}
    expenses_db["2"] = {"id": "2", "title": "Bus ticket", "amount": 2.5, "category": "Travel", "date": "2026-03-31"}

    res = client.get("/expenses?search=co")
    assert res.status_code == 200
    assert len(res.json()) == 1
    assert res.json()[0]["title"] == "Coffee"


def test_delete_expense():
    expenses_db["1"] = {"id": "1", "title": "Coffee", "amount": 10.0, "category": "Food", "date": "2026-03-30"}

    res = client.delete("/expenses/1")
    assert res.status_code == 200
    assert "1" not in expenses_db
