from pydantic import BaseModel
from typing import List


class DepartmentResponse(BaseModel):
    id: int
    name: str


class CourseResponse(BaseModel):
    id: int
    name: str
    status: str


class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: List[CourseResponse]