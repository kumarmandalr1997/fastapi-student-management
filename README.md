
# Student Management System

Project 01 of the 90-Day FastAPI Learning Course.

## Developer

Rohit Kumar Mandal

## Project Objective

Learn FastAPI through the development of a practical
Student Management System.

## Technology Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Git and GitHub

## Installation

Create a virtual environment:

    python -m venv .venv

Activate the virtual environment on Windows:

    .venv\Scripts\activate

Install dependencies:

    python -m pip install -r requirements.txt

## Run the Application

    python -m uvicorn app.main:app --reload --port 8002

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /health | Application health check |
| GET | /docs | Swagger documentation |
| GET | /redoc | ReDoc documentation |
| GET | /openapi.json | OpenAPI specification |

## Planned Features

- Student registration
- Student listing
- Student details
- Student update and deletion
- Data validation
- PostgreSQL integration
- SQLAlchemy ORM
- Database migrations
- Searching and pagination
- Authentication and authorization
- Automated testing
- Docker deployment

## Project Status

Under development.

## Learning Progress

See PROGRESS.md for daily learning progress.
