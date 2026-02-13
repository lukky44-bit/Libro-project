# tests/test_api.py
def test_api_borrow_return(client):
    book_res = client.post(
        "/books/",
        json={
            "title": "API Book",
            "author": "API",
            "isbn": "999",
            "publication_year": 2024,
            "total_copies": 1,
        },
    )
    book_id = book_res.json()["id"]

    user_res = client.post(
        "/users/", json={"name": "API User", "email": "api@test.com"}
    )
    user_id = user_res.json()["id"]

    borrow_res = client.post(f"/books/{book_id}/borrow", json={"user_id": user_id})
    assert borrow_res.status_code == 200

    loan_id = borrow_res.json()["id"]

    return_res = client.post(f"/loans/{loan_id}/return")
    assert return_res.status_code == 200
