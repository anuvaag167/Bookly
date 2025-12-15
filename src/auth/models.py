from sqlmodel import SQLModel, Field, Column
import uuid
import sqlalchemy.dialects.postgresql as pg
import datetime
from sqlalchemy import func


class User(SQLModel, table=True):
    __tablename__ = "users"

    uid: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            default=uuid.uuid4,
        )
    )
    username: str
    email: str
    first_name: str
    last_name: str
    is_verified: bool = Field(default=False)
    password_hash: str = Field(exclude=True)

    created_at: datetime.datetime = Field(
        default_factory=datetime.datetime.utcnow,
        sa_column=Column(pg.TIMESTAMP, server_default=func.now()),
    )

    update_at: datetime.datetime = Field(
        default_factory=datetime.datetime.utcnow,
        sa_column=Column(pg.TIMESTAMP, server_default=func.now()),
    )

    def __repr__(self) -> str:
        return f"<User {self.username}>"
