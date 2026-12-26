from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Expense Tracker API")

expenses = [
    {"id": 1, "title": "bus ticket", "amount": 40, "category": "travel"},
    {"id": 2, "title": "lunch", "amount": 120, "category": "food"},
    {"id": 3, "title": "notebook", "amount": 60, "category": "study"}
]

class ExpenseCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    amount: int = Field(gt=0)
    category: str

class ExpenseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    amount: int | None = Field(default=None, gt=0)
    category: str | None = None

# ===============================================
# PATCH ROUTES
# ===============================================

@app.patch("/expenses/{expense_id}")
def update_expense(expense_id: int, changes: ExpenseUpdate):
    expense = find_expense(expense_id)
    expense.update(changes.model_dump(exclude_none=True))
    return expense

# ===============================================
# DELETE ROUTES
# ===============================================

@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    expense = find_expense(expense_id)
    expenses.remove(expense)

# ===============================================
# GET ROUTES
# ===============================================

@app.get("/")
def home():
    return {"message": "Expense Tracker API is Running!"}

@app.get("/expenses")
def list_expenses():
    return expenses

@app.get("/expenses/{expense_id}")
def get_expense(expense_id: int):
    return find_expense(expense_id)    

@app.get("/summary")
def get_summary():
    return {"count": len(expenses), "total": sum(expense["amount"] for expense in expenses)}


@app.get("/summary/{category}")
def get_category_summary(category: str):
    matching = [expense for expense in expenses if expense["category"] == category]
    if not matching:
        raise HTTPException(status_code=404, detail="Category Not Found!")
    return {
        "category": category,
        "count": len(matching),
        "total": sum(expense["amount"] for expense in matching)
    }


# ===============================================
# POST ROUTES
# ===============================================

def find_expense(expense_id: int):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise HTTPException(status_code=404, detail="Expense Not Found!")

@app.post("/expenses", status_code=201)
def create_expense(new_expense: ExpenseCreate):
    next_id = max((expense["id"] for expense in expenses), default=0) + 1
    expense = {"id": next_id, **new_expense.model_dump()}
    expenses.append(expense)
    return expense