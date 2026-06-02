from advanced_alchemy.repository import SQLAlchemyAsyncRepository
from typing import Any
from uuid import UUID

from backend.expense.db.models.expense import Expense
from advanced_alchemy.service import SQLAlchemyAsyncRepositoryService
from backend.expense.lib.deps import create_service_provider
from backend.expense.domain.expense.categories import validate_category

class ExpenseService(SQLAlchemyAsyncRepositoryService[Expense]):
    class ExpenseRepository(SQLAlchemyAsyncRepository[Expense]):
        model_type = Expense

    repository_type = ExpenseRepository

    @staticmethod
    def _apply_category_validation(data: Any) -> None:
        category = data.category
        if category:
            data.category = validate_category(category)
    
    async def create(
        self,
        data: Any,
    ) -> Expense:
        self._apply_category_validation(data)
        return await super().create(data)

    async def update(
        self,
        data: Any,
        item_id: UUID,
    ) -> Expense:
        self._apply_category_validation(data)
        return await super().update(data, item_id)

provide_expense_service = create_service_provider(
    ExpenseService
)