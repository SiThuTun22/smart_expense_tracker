from backend.expense.db.models.expense import Expense

from advanced_alchemy.extensions.litestar.dto import SQLAlchemyDTO,SQLAlchemyDTOConfig


class ExpenseWriteDTO(SQLAlchemyDTO[Expense]):
    config = SQLAlchemyDTOConfig(exclude={"id","created_at","updated_at"})

class ExpenseReadDTO(SQLAlchemyDTO[Expense]):
    config = SQLAlchemyDTOConfig()