from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()


class Book(BaseModel):
    title: str
    author: str
    category: str
    price: float
    quantity: int


books = {
    1: {
        "title": "Lập trình Python",
        "author": "Nguyễn Văn A",
        "category": "CNTT",
        "price": 150000,
        "quantity": 20,
    },
    2: {
        "title": "Java Core",
        "author": "Trần Văn B",
        "category": "CNTT",
        "price": 180000,
        "quantity": 15,
    },
    3: {
        "title": "Doraemon",
        "author": "Fujiko",
        "category": "Truyện",
        "price": 50000,
        "quantity": 30,
    },
}

next_id = 4


# API 1: Lấy tất cả sách
@app.get("/books")
def get_books():
    result = []

    for book_id, book in books.items():
        data = {"id": book_id}
        data.update(book)
        result.append(data)

    return {
        "message": "Lấy tất cả sách thành công",
        "data": result,
    }


# API 2: Lấy chi tiết sách
@app.get("/books/{book_id}")
def get_detail_book(book_id: int):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách",
        )

    data = {"id": book_id}
    data.update(books[book_id])

    return {
        "message": "Lấy chi tiết sách thành công",
        "data": data,
    }


# API 3: Thêm sách
@app.post("/books", status_code=status.HTTP_201_CREATED)
def add_book(book: Book):
    global next_id

    book_data = book.model_dump()

    books[next_id] = book_data

    data = {"id": next_id}
    data.update(book_data)

    next_id += 1

    return {
        "message": "Thêm sách thành công",
        "data": data,
    }


# API 4: Cập nhật sách
@app.put("/books/{book_id}")
def update_book(book_id: int, book: Book):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách",
        )

    books[book_id] = book.model_dump()

    data = {"id": book_id}
    data.update(books[book_id])

    return {
        "message": "Cập nhật sách thành công",
        "data": data,
    }


# API 5: Xóa sách
@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách",
        )

    del books[book_id]

    return {
        "message": "Xóa sách thành công",
    }


# API 6: Tìm kiếm theo tên sách
@app.get("/books/search")
def search_book(title: str):
    result = []

    for book_id, book in books.items():
        if title.lower() in book["title"].lower():
            data = {"id": book_id}
            data.update(book)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sách",
        )

    return {
        "message": "Tìm kiếm sách thành công",
        "data": result,
    }


# API 7: Lọc theo thể loại
@app.get("/books/filter")
def filter_books(category: str):
    result = []

    for book_id, book in books.items():
        if book["category"].lower() == category.lower():
            data = {"id": book_id}
            data.update(book)
            result.append(data)

    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có sách thuộc thể loại này",
        )

    return {
        "message": f"Lọc sách theo thể loại '{category}' thành công",
        "data": result,
    }