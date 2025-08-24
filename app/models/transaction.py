# app/models.py

from typing import Optional
from sqlmodel import SQLModel, Field
from datetime import date

class Transaction(SQLModel, table=True):
    __tablename__ = "transactions"

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    amount: float
    date_issued: date = Field(default_factory=date.today)


class TransactionCreate(SQLModel):
    title: str
    amount: float
    date_issued: Optional[date] = None  # Optional on input


class TransactionRead(SQLModel):
    id: int
    title: str
    amount: float
    date_issued: date
