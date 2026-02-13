from sqlalchemy.orm import Session
from sqlalchemy import select
from datetime import datetime, timedelta
from fastapi import HTTPException, status

from . import models, schemas


def create_book(db: Session, book: schemas.BookCreate):
    db_book = models.Book(
        title=book.title,
        author=book.author,
        isbn=book.isbn,
        publication_year=book.publication_year,
        total_copies=book.total_copies,
        available_copies=book.total_copies,
    )
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book


def get_book(db: Session, book_id: int):
    return db.query(models.Book).filter(models.Book.id == book_id).first()


def get_books(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Book).offset(skip).limit(limit).all()


def delete_book(db: Session, book_id: int):
    book = get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()


def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(name=user.name, email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def borrow_book(db: Session, book_id: int, user_id: int):
    book = (
        db.query(models.Book)
        .filter(models.Book.id == book_id)
        .with_for_update()
        .first()
    )

    if not book or book.available_copies <= 0:
        raise HTTPException(status_code=412, detail="Book not available")

    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    book.available_copies -= 1

    loan = models.Loan(
        book_id=book_id,
        user_id=user_id,
        borrow_date=datetime.utcnow(),
        due_date=datetime.utcnow() + timedelta(days=14),
        status="borrowed",
    )

    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan


def return_book(db: Session, loan_id: int):
    loan = (
        db.query(models.Loan)
        .filter(models.Loan.id == loan_id)
        .with_for_update()
        .first()
    )

    if not loan or loan.status != "borrowed":
        raise HTTPException(status_code=412, detail="Invalid loan")

    book = (
        db.query(models.Book)
        .filter(models.Book.id == loan.book_id)
        .with_for_update()
        .first()
    )

    book.available_copies += 1
    loan.status = "returned"
    loan.return_date = datetime.utcnow()

    db.add(loan)
    db.commit()
    db.refresh(loan)
    return loan


def update_book(db: Session, book_id: int, book: schemas.BookCreate):
    db_book = get_book(db, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")

    diff = book.total_copies - db_book.total_copies

    db_book.title = book.title
    db_book.author = book.author
    db_book.isbn = book.isbn
    db_book.publication_year = book.publication_year
    db_book.total_copies = book.total_copies
    db_book.available_copies += diff

    if db_book.available_copies < 0:
        raise HTTPException(status_code=400, detail="Invalid total copies")

    db.commit()
    db.refresh(db_book)
    return db_book


def get_loan(db: Session, loan_id: int):
    return db.query(models.Loan).filter(models.Loan.id == loan_id).first()


def get_loans(
    db: Session,
    user_id: int = None,
    book_id: int = None,
    loan_status: str = None,
    skip: int = 0,
    limit: int = 100,
):
    query = db.query(models.Loan)

    if user_id:
        query = query.filter(models.Loan.user_id == user_id)
    if book_id:
        query = query.filter(models.Loan.book_id == book_id)
    if loan_status:
        query = query.filter(models.Loan.status == loan_status)

    return query.offset(skip).limit(limit).all()
