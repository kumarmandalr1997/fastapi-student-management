
from fastapi import FastAPI

from app.routers.students import router as students_router


app = FastAPI(
    title="Student Management API",
    description="A project-based FastAPI learning application",
    version="1.0.0"
)


app.include_router(students_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Student Management API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
