from enum import StrEnum
from litestar.exceptions import ClientException

class ExpenseCategory(StrEnum):
    FOOD = "Food"
    GROCERY = "Grocery"
    TRANSPORTATION = "Transportation"
    ELECTRIC_BILL = "Electric Bill"
    RENT = "Rent"
    ENTERTAINMENT = "Entertainment"
    HEALTHCARE = "Healthcare"
    SHOPPING = "Shopping"
    OTHER = "Other"


def validate_category(value: str) -> str:
    try:
        return ExpenseCategory(value).value
    except ValueError:
        valid = ", ".join(category.value for category in ExpenseCategory)
        raise ClientException(
            detail=f"Invalid category '{value}'. Must be one of: {valid}",
            status_code=400,
        )