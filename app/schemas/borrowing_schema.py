from pydantic import BaseModel


class BorrowingCreate(BaseModel):
    student_id: int
    book_id: int


class BorrowingResponse(BorrowingCreate):
    id: int

    class Config:
        from_attributes = True
