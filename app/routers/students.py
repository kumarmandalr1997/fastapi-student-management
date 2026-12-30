
from fastapi import APIRouter, HTTPException, Query

from app.data.students import students


router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# Reusable helper function
def find_student_by_id(student_id: int) -> dict:

    for student in students:
        if student["id"] == student_id:
            return student

    raise HTTPException(
        status_code=404,
        detail=f"Student with ID {student_id} not found"
    )


# Get students with filtering, searching and pagination
@router.get("/")
def get_students(
    age: int | None = Query(
        default=None,
        ge=1,
        le=120
    ),
    course: str | None = Query(
        default=None,
        min_length=1,
        max_length=100
    ),
    is_active: bool | None = None,
    search: str | None = Query(
        default=None,
        min_length=1,
        max_length=100
    ),
    min_marks: float | None = Query(
        default=None,
        ge=0,
        le=100
    ),
    max_marks: float | None = Query(
        default=None,
        ge=0,
        le=100
    ),
    skip: int = Query(
        default=0,
        ge=0
    ),
    limit: int = Query(
        default=10,
        ge=1,
        le=100
    )
):

    # Validate marks range
    if (
        min_marks is not None
        and max_marks is not None
        and min_marks > max_marks
    ):
        raise HTTPException(
            status_code=422,
            detail="min_marks cannot be greater than max_marks"
        )

    # Copy original student list
    filtered_students = students.copy()

    # Filter by age
    if age is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["age"] == age
        ]

    # Filter by course
    if course is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["course"].lower() == course.lower()
        ]

    # Filter by active status
    if is_active is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["is_active"] == is_active
        ]

    # Search by student name
    if search is not None:
        filtered_students = [
            student
            for student in filtered_students
            if search.lower() in student["name"].lower()
        ]

    # Filter by minimum marks
    if min_marks is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["marks"] >= min_marks
        ]

    # Filter by maximum marks
    if max_marks is not None:
        filtered_students = [
            student
            for student in filtered_students
            if student["marks"] <= max_marks
        ]

    # Count matching records before pagination
    total = len(filtered_students)

    # Apply pagination
    paginated_students = filtered_students[
        skip:skip + limit
    ]

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "returned": len(paginated_students),
        "data": paginated_students
    }


# Get total student count
@router.get("/count")
def get_student_count():
    return {
        "total_students": len(students)
    }


# Get a student by ID
@router.get("/{student_id}")
def get_student(student_id: int):
    return find_student_by_id(student_id)


# Get student marks
@router.get("/{student_id}/marks")
def get_student_marks(student_id: int):

    student = find_student_by_id(student_id)

    return {
        "student_id": student["id"],
        "name": student["name"],
        "marks": student["marks"]
    }
