
from fastapi import FastAPI

app = FastAPI(
    title="Student Management API",
    description="A project-based FastAPI learning application",
    version="1.0.0"
)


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
