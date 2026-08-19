from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from schema.enrollment import EnrollmentCreate
from services.enrollment_service import create_enrollment


router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"]
)


@router.post("", status_code=201)
def create(
    data: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return create_enrollment(
        db,
        data.student_id,
        data.course_id
    )