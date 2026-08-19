from fastapi import FastAPI

from routers.students import router as student_router
from routers.enrollments import router as enrollment_router


app = FastAPI(
    title="BTTH SS18",
    description="API quản lý sinh viên và đăng ký khóa học",
    version="1.0.0"
)

app.include_router(student_router)

app.include_router(enrollment_router)
@app.get("/")
def Home():
    return {
        "message": "Chạy thành công"    
    }