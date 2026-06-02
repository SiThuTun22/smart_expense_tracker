from litestar.plugins.sqlalchemy import base, repository

from sqlalchemy.orm import Mapped, Session, sessionmaker,mapped_column

class Expense(base.UUIDAuditBase):
    __tablename__: str = "expenses"

    category: Mapped[str] = mapped_column(nullable=False)
    amount: Mapped[float] = mapped_column(nullable=False)
    description: Mapped[str] = mapped_column(nullable=False)