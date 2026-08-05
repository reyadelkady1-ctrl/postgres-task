from fastapi import FastAPI

from app.database import Base, engine

from app.models.student_model import Student
from app.models.book_model import Book
from app.models.borrowing_model import Borrowing

from app.routers.student_router import router as student_router
from app.routers.book_router import router as book_router
from app.routers.borrowing_router import router as borrowing_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library System")

app.include_router(student_router)
app.include_router(book_router)
app.include_router(borrowing_router)


@app.get("/")
def root():
    return {"message": "Library API is running"}