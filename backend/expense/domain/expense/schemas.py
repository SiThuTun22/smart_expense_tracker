from dataclasses import dataclass
from uuid import UUID

@dataclass
class Expense:
    id : UUID
    category: str
    amount : float
    description : str

    

