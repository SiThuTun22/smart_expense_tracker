from advanced_alchemy.extensions.litestar import (
    async_autocommit_before_send_handler,
)
from litestar.plugins.sqlalchemy import (
    SQLAlchemyAsyncConfig,
    SQLAlchemyInitPlugin,
    SQLAlchemySerializationPlugin,
)

db_config = SQLAlchemyAsyncConfig(
    # Try 5432 if 5433 continues to refuse connection
    connection_string="postgresql+asyncpg://postgres:postgres@localhost:5432/expense_tracker",
    before_send_handler=async_autocommit_before_send_handler,
)