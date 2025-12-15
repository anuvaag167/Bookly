# src/books/models.py

from sqlmodel import SQLModel, Field, Column
import sqlalchemy.dialects.postgresql as pg
from datetime import datetime, date
import uuid
from sqlalchemy import func


class Book(SQLModel, table=True): 
    __tablename__="books"

    uid: uuid.UUID = Field(
        sa_column = Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4
        )
    )
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str
    
    created_at: datetime = Field(
    default_factory=datetime.utcnow,
    sa_column=Column(pg.TIMESTAMP, server_default=func.now())
)

    update_at: datetime = Field(
    default_factory=datetime.utcnow,
    sa_column=Column(pg.TIMESTAMP, server_default=func.now())
)


    def __repr__(self):
        return f"<Book{self.title}>"