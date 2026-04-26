from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from config import settings


engine = create_async_engine(settings.database_url, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    from database.models import Agent, Workflow, Execution, Message  # noqa
    from sqlalchemy import text
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        for stmt in [
            "ALTER TABLE workflows ADD COLUMN execution_mode VARCHAR DEFAULT 'sequential'",
            "ALTER TABLE workflows ADD COLUMN orchestration_prompt TEXT DEFAULT ''",
        ]:
            try:
                await conn.execute(text(stmt))
            except Exception:
                pass
