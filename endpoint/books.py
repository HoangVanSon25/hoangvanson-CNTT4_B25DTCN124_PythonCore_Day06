from fastapi import APIRouter, HTTPException, status
from schemas.books import BookCreate, BookResponse
router = APIRouter(prefix="/api", tags=["Books"])

books_db = []
book_id_counter = 1


@router.post("/books", response_model=BookResponse)
def create_books(books: BookCreate):
    global book_id_counter
    new_book = BookResponse(
        id=book_id_counter,
        **books.model_dump()
    )
    books_db.append(new_book)
    book_id_counter += 1
    return new_book


@router.get("/book{id}", response_model=BookResponse)
def get_book(id: int):
    for book in books_db:
        if book.id == id:
            return book

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Không tìm thấy sách bạn muốn tìm")
