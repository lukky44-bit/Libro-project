# tests/test_crud.py
from app import crud, schemas


def test_borrow_and_return_book(db):
    book = crud.create_book(
        db,
        schemas.BookCreate(
            title="Test",
            author="Author",
            isbn="123",
            publication_year=2024,
            total_copies=1,
        ),
    )

    user = crud.create_user(db, schemas.UserCreate(name="User", email="user@test.com"))

    loan = crud.borrow_book(db, book.id, user.id)
    assert loan.status == "borrowed"

    updated_book = crud.get_book(db, book.id)
    assert updated_book.available_copies == 0

    returned = crud.return_book(db, loan.id)
    assert returned.status == "returned"

    updated_book = crud.get_book(db, book.id)
    assert updated_book.available_copies == 1
