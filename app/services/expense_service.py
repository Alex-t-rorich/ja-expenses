from typing import List, Optional
from sqlalchemy.orm import Session

from app.crud.expense import expense_crud
from app.schemas.expense import ExpenseCreate, ExpenseUpdate
from app.models.expense import Expense


class ExpenseService:
    """
    Business logic layer for expenses.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_expenses(self, skip: int = 0, limit: int = 100) -> List[Expense]:
        """
        Get all expenses with pagination.
        """
        return expense_crud.get_multi(self.db, skip=skip, limit=limit)

    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """
        Get expense by ID.
        """
        return expense_crud.get(self.db, id=expense_id)

    def create_expense(self, expense_in: ExpenseCreate) -> Expense:
        """
        Create new expense.
        """
        return expense_crud.create(self.db, obj_in=expense_in)

    def update_expense(self, expense_id: int, expense_in: ExpenseUpdate) -> Optional[Expense]:
        """
        Update expense.
        """
        expense = expense_crud.get(self.db, id=expense_id)
        if not expense:
            return None
        return expense_crud.update(self.db, db_obj=expense, obj_in=expense_in)

    def delete_expense(self, expense_id: int) -> bool:
        """
        Delete expense.
        """
        expense = expense_crud.get(self.db, id=expense_id)
        if not expense:
            return False
        expense_crud.remove(self.db, id=expense_id)
        return True
