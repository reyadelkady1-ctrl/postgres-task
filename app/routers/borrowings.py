from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.borrowing_schema import BorrowingCreate, BorrowingResponse
from app.services.borrowing_service import create_borrowing, get_borrowings

router = APIRouter(prefix="/borrowings", tags=["Borrowings"])


@router.post("/", response_model=BorrowingResponse)
def add_borrowing(
    borrowing: BorrowingCreate,
    db: Session = Depends(get_db)
):
    return create_borrowing(db, borrowing)


@router.get("/", response_model=list[BorrowingResponse])
def read_borrowings(db: Session = Depends(get_db)):
    return get_borrowings(db)
