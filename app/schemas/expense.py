from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class ExpenseBase(BaseModel):
    """
    Base Pydantic schema for Expense.
    """
    title: str
    description: Optional[str] = None
    amount: float
    category: Optional[str] = None


class ExpenseCreate(ExpenseBase):
    """
    Schema for creating an expense.
    """
    pass


class ExpenseUpdate(BaseModel):
    """
    Schema for updating an expense.
    """
    title: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None


class Expense(ExpenseBase):
    """
    Schema for expense response.
    """
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
