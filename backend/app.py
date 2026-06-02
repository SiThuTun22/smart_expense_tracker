from litestar import Litestar
from litestar.openapi.config import OpenAPIConfig
from litestar.openapi.plugins import ScalarRenderPlugin
from litestar.plugins.sqlalchemy import SQLAlchemyInitPlugin, SQLAlchemySerializationPlugin
from backend.expense.domain.expense.controller import ExpenseController
from backend.expense.config.config import db_config
from backend.expense.db.models.expense import Expense

async def on_startup() -> None:
    """Initializes the database by creating tables if they do not exist."""
    async with db_config.get_engine().begin() as conn:
        await conn.run_sync(Expense.metadata.create_all)

app = Litestar(
    route_handlers=[ExpenseController],
    debug=True,
    on_startup=[on_startup],
    plugins=[SQLAlchemyInitPlugin(config=db_config), SQLAlchemySerializationPlugin()],
    openapi_config= OpenAPIConfig(
        title="Litestar Example",
        description = "Example of Litestar with Scalar OpenAPI docs",
        version="0.0.1",
        render_plugins=[ScalarRenderPlugin()],
    )
)