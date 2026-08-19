from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from services.student_service import get_student_detail


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/{student_id}")
def get_detail(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_detail(
        db,
        student_id
    )