from sqlalchemy.orm import Session
from fastapi import HTTPException

from model.students import Student
from model.course import Course
from model.enrollments import Enrollment


def create_enrollment(
    db: Session,
    student_id: int,
    course_id: int
):


    student = (
        db.query(Student)
        .filter(Student.id == student_id)
        .first()
    )

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    if student.status != "ACTIVE":
        raise HTTPException(
            status_code=400,
            detail="Student is not active"
        )

    course = (
        db.query(Course)
        .filter(Course.id == course_id)
        .first()
    )

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    if course.status != "OPEN":
        raise HTTPException(
            status_code=400,
            detail="Course is not open"
        )

    existing_enrollment = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == student_id,
            Enrollment.course_id == course_id
        )
        .first()
    )

    if existing_enrollment:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled in this course"
        )

    new_enrollment = Enrollment(
        student_id=student_id,
        course_id=course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return {
        "message": "Thêm thành công",
        "data": new_enrollment
    }