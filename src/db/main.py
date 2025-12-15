# src/db/main.py

from sqlmodel import create_engine, text, SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker

from src.config import Config



async_engine = AsyncEngine(create_engine(
    url=Config.DATABASE_URL,
    echo=True
))

#define async function for async pg driver and asyncengine(sqlalchemy) engine
#handle many requests at the same time
#not block the server while waiting for the DB
async def init_db(): 
    async with async_engine.begin() as conn: #create db connection inside a transaction
        from src.books.models import Book

        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session()->AsyncSession:
    Session = sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with Session() as session:
        yield session