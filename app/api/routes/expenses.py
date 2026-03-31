from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.schemas.expense import Expense, ExpenseCreate, ExpenseUpdate
from app.services.expense_service import ExpenseService

router = APIRouter()


@router.get("/", response_model=List[Expense])
def get_expenses(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Retrieve expenses.
    """
    service = ExpenseService(db)
    expenses = service.get_expenses(skip=skip, limit=limit)
    return expenses


@router.get("/{expense_id}", response_model=Expense)
def get_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    """
    Get expense by ID.
    """
    service = ExpenseService(db)
    expense = service.get_expense(expense_id)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@router.post("/", response_model=Expense, status_code=201)
def create_expense(
    expense_in: ExpenseCreate,
    db: Session = Depends(get_db)
):
    """
    Create new expense.
    """
    service = ExpenseService(db)
    expense = service.create_expense(expense_in)
    return expense


@router.put("/{expense_id}", response_model=Expense)
def update_expense(
    expense_id: int,
    expense_in: ExpenseUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an expense.
    """
    service = ExpenseService(db)
    expense = service.update_expense(expense_id, expense_in)
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@router.delete("/{expense_id}", status_code=204)
def delete_expense(
    expense_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an expense.
    """
    service = ExpenseService(db)
    success = service.delete_expense(expense_id)
    if not success:
        raise HTTPException(status_code=404, detail="Expense not found")
    return None
