from uuid import UUID
from litestar.controller import Controller
from litestar import post,get,put,delete
from backend.expense.domain.expense.categories import ExpenseCategory
from backend.expense.domain.expense.services import provide_expense_service, ExpenseService
from backend.expense.db.models.expense import Expense
from backend.expense.lib.dto import ExpenseReadDTO,ExpenseWriteDTO
class ExpenseController(Controller):
    path = "/expense"
    dependencies = {"expense_service":provide_expense_service}
    return_dto = ExpenseReadDTO

    @get(path="/categories")
    async def list_categories(self) -> list[str]:
        return [category.value for category in ExpenseCategory]


    @get(path="/list",return_dto=ExpenseReadDTO)
    async def get_list(self, expense_service: ExpenseService) -> list[Expense]:
        return await expense_service.list()

    @post(path="/create",dto=ExpenseWriteDTO)
    async def create_expense(self, expense_service: ExpenseService, data: Expense) -> Expense:
        return await expense_service.create(data)

    @put(path="/update/{expense_id:uuid}",dto=ExpenseWriteDTO)
    async def update_expense(self, expense_service: ExpenseService, data: Expense, expense_id: UUID) -> Expense:
        return await expense_service.update(data, item_id= expense_id)

    @delete(path="/delete/{expense_id:uuid}")
    async def delete_expense(self, expense_service: ExpenseService, expense_id: UUID) -> None:
        await expense_service.delete(expense_id)


    
