from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from .database import get_db
from . import crud, schemas

app = FastAPI(title="LibroAPI")


@app.post("/books/", response_model=schemas.Book)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, book)


@app.get("/books/{book_id}", response_model=schemas.Book)
def read_book(book_id: int, db: Session = Depends(get_db)):
    return crud.get_book(db, book_id)


@app.get("/books/", response_model=list[schemas.Book])
def read_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_books(db, skip, limit)


@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    crud.delete_book(db, book_id)
    return {"message": "Book deleted"}


@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)


@app.get("/users/{user_id}", response_model=schemas.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    return crud.get_user(db, user_id)


@app.post("/books/{book_id}/borrow", response_model=schemas.Loan)
def borrow_book(
    book_id: int, request: schemas.BookBorrowRequest, db: Session = Depends(get_db)
):
    return crud.borrow_book(db, book_id, request.user_id)


@app.post("/loans/{loan_id}/return", response_model=schemas.Loan)
def return_book(loan_id: int, db: Session = Depends(get_db)):
    return crud.return_book(db, loan_id)


@app.put("/books/{book_id}", response_model=schemas.Book)
def update_book(book_id: int, book: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.update_book(db, book_id, book)


@app.get("/loans/{loan_id}", response_model=schemas.Loan)
def read_loan(loan_id: int, db: Session = Depends(get_db)):
    return crud.get_loan(db, loan_id)


@app.get("/loans/", response_model=list[schemas.Loan])
def read_loans(
    user_id: int = None,
    book_id: int = None,
    status: str = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
):
    return crud.get_loans(db, user_id, book_id, status, skip, limit)
