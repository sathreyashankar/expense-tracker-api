from fastapi import FastAPI

app = FastAPI(title = "Expense Tracker API")

expenses = [
    {"id": 1, "title": "bus ticket", "amount": 40, "category": "travel"},
    {"id": 2, "title": "lunch", "amount": 120, "category": "food"},
    {"id": 3, "title": "notebook", "amount": 60, "category": "study"}
]

@app.get("/")
def home():
    return {"message": "Expense Tracker API is Running!"}

@app.get("/expenses")
def list_expenses():
    return expenses

@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    return {"error": "Expense not found"}


@app.get("/summary")
def get_summary():
    return {"count": len(expenses), "total": sum(expense["amount"] for expense in expenses)}