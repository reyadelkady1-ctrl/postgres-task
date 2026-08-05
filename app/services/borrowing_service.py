from sqlalchemy.orm import Session

from app.models.borrowing_model import Borrowing
from app.schemas.borrowing_schema import BorrowingCreate


def create_borrowing(db: Session, borrowing: BorrowingCreate):
    new_borrowing = Borrowing(
        student_id=borrowing.student_id,
        book_id=borrowing.book_id
    )

    db.add(new_borrowing)
    db.commit()
    db.refresh(new_borrowing)

    return new_borrowing


def get_borrowings(db: Session):
    return db.query(Borrowing).all()
