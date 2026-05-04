
from fastapi import FastAPI, HTTPException
import asyncio
from datetime import datetime, timedelta

app = FastAPI(
    title="LIMKOKWING UNIVERSITY LIBRARY",
    description="Async API for university Library management",
    version="1.0.0"
)
   

# Fake database
books = [
    {"id": 1, "title": "Python Basics", "available": True},
    {"id": 2, "title": "FastAPI Guide", "available": True},
]

borrowed_books = []  # stores borrow records


# 1️⃣ SEARCH BOOKS
@app.get("/search")
async def search_books(query: str):
    await asyncio.sleep(0.2)  # simulate async work
    results = [book for book in books if query.lower() in book["title"].lower()]
    return {"results": results}


# 2️⃣ BORROW BOOK
@app.post("/borrow/{book_id}")
async def borrow_book(book_id: int, user: str):
    await asyncio.sleep(0.2)

    for book in books:
        if book["id"] == book_id:
            if not book["available"]:
                raise HTTPException(status_code=400, detail="Book not available")

            book["available"] = False

            record = {
                "book_id": book_id,
                "user": user,
                "borrow_date": datetime.now(),
                "due_date": datetime.now() + timedelta(days=7)
            }

            borrowed_books.append(record)

            return {"message": f"{user} borrowed book", "record": record}

    raise HTTPException(status_code=404, detail="Book not found")


# 3️⃣ RETURN BOOK
@app.post("/return/{book_id}")
async def return_book(book_id: int, user: str):
    await asyncio.sleep(0.2)

    for record in borrowed_books:
        if record["book_id"] == book_id and record["user"] == user:
            borrowed_books.remove(record)

            for book in books:
                if book["id"] == book_id:
                    book["available"] = True

            return {"message": f"{user} returned book"}

    raise HTTPException(status_code=404, detail="Record not found")


# 4️⃣ CHECK OVERDUE
@app.get("/overdue")
async def check_overdue():
    await asyncio.sleep(0.2)

    now = datetime.now()
    overdue = [
        record for record in borrowed_books
        if record["due_date"] < now
    ]

    return {"overdue_books": overdue} 
