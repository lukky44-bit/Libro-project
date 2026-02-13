from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    publication_year: int
    total_copies: int


class BookCreate(BookBase):
    pass


class Book(BookBase):
    id: int
    available_copies: int

    class Config:
        orm_mode = True


class UserBase(BaseModel):
    name: str
    email: EmailStr


class UserCreate(UserBase):
    pass


class User(UserBase):
    id: int

    class Config:
        orm_mode = True


class LoanBase(BaseModel):
    book_id: int
    user_id: int
    borrow_date: datetime
    due_date: datetime
    return_date: Optional[datetime]
    status: str


class LoanCreate(BaseModel):
    book_id: int
    user_id: int


class Loan(LoanBase):
    id: int

    class Config:
        orm_mode = True


class BookBorrowRequest(BaseModel):
    user_id: int


class BookReturnRequest(BaseModel):
    loan_id: int
