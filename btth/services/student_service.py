from sqlalchemy.orm import Session
from fastapi import HTTPException

from model.students import Student
from model.departments import Department
from model.enrollments import Enrollment
from model.course import Course


def get_student_detail(db: Session, student_id: int):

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

    department = (
        db.query(Department)
        .filter(
            student.departments_id
        )
        .first()
    )

    enrollments = (
        db.query(Enrollment)
        .filter(
            Enrollment.student_id == student_id
        )
        .all()
    )

    courses = []

    for enrollment in enrollments:

        course = (
            db.query(Course)
            .filter(
                Course.id == enrollment.course_id
            )
            .first()
        )

        if course:
            courses.append(course)

    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": department,
        "courses": courses
    }