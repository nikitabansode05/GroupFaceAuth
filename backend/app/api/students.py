
from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Form
)

from pydantic import TypeAdapter, EmailStr, ValidationError

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.database import get_db

from app.repositories.student_repository import (
    get_student_by_roll_number,
    get_student_by_email,
    create_student
)

from app.services.face_recognition import (
    generate_face_embedding
)

from app.schemas.student_schema import (
    StudentRegistrationResponse
)

from fastapi.responses import FileResponse

from app.models.student import Student

from app.repositories.student_repository import (
    get_students,
    count_students
)

from app.schemas.student_schema import (
    StudentListResponse
)

import logging

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/api/students",
    tags=["Students"]
)


# Store uploaded photographs
UPLOAD_DIR = (
    Path(__file__).resolve().parents[1]
    / "uploads"
    / "student_photos"
)

MAX_IMAGE_SIZE = 5 * 1024 * 1024

ALLOWED_TYPES = {
    "image/jpeg": ".jpg",
    "image/png": ".png"
}


@router.post(
    "/register",
    response_model=StudentRegistrationResponse
)
async def register_student(

    full_name: str = Form(...),
    roll_number: str = Form(...),
    email: str | None = Form(default=None),
    department: str = Form(...),
    academic_year: int = Form(..., ge=1, le=4),
    division: str = Form(...),

    photo: UploadFile = File(...),

    db: Session = Depends(get_db)

):

    # 1. Clean and validate student information

    full_name = full_name.strip()
    roll_number = roll_number.strip()
    department = department.strip()
    division = division.strip()

    if not all([
        full_name,
        roll_number,
        department,
        division
    ]):
        raise HTTPException(
            status_code=422,
            detail="Student details cannot be empty"
        )

    if len(full_name) > 120 or len(roll_number) > 50:
        raise HTTPException(
            status_code=422,
            detail="Student name or roll number is too long"
        )

    if len(department) > 100 or len(division) > 20:
        raise HTTPException(
            status_code=422,
            detail="Department or division is too long"
        )

    if email:
        email = email.strip()

        try:
            email = str(
                TypeAdapter(EmailStr).validate_python(email)
            )
        except ValidationError:
            raise HTTPException(
                status_code=422,
                detail="Invalid email address"
            )

    # 2. Check duplicate roll number

    existing_student = get_student_by_roll_number(
        db,
        roll_number
    )

    if existing_student:
        raise HTTPException(
            status_code=409,
            detail="Roll number already registered"
        )

    # 3. Check duplicate email

    if email:
        existing_email = get_student_by_email(
            db,
            email
        )

        if existing_email:
            raise HTTPException(
                status_code=409,
                detail="Email already registered"
            )

    # 4. Validate uploaded photograph

    if photo.content_type not in ALLOWED_TYPES:
        raise HTTPException(
            status_code=400,
            detail="Only JPG and PNG photographs are allowed"
        )

    image_bytes = await photo.read(MAX_IMAGE_SIZE + 1)

    if len(image_bytes) > MAX_IMAGE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="Photograph must be smaller than 5 MB"
        )

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Uploaded photograph is empty"
        )

    # 5. Generate face embedding

    try:

        embedding = generate_face_embedding(image_bytes)

    except ValueError as exception:

        raise HTTPException(
            status_code=422,
            detail=str(exception)
        )

    except Exception as exception:

        logger.exception("Face recognition processing failed")

        raise HTTPException(
            status_code=500,
            detail=f"Face recognition processing failed: {str(exception)}"
        )

    # 6. Save photograph

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    extension = ALLOWED_TYPES[photo.content_type]

    filename = f"{uuid4().hex}{extension}"

    photo_path = UPLOAD_DIR / filename

    photo_path.write_bytes(image_bytes)

    # 7. Save student details and embedding

    student_data = {
        "full_name": full_name,
        "roll_number": roll_number,
        "email": email,
        "department": department,
        "academic_year": academic_year,
        "division": division,
        "photo_path": str(
            photo_path.relative_to(UPLOAD_DIR.parents[1])
        ),
        "face_embedding": embedding,
        "is_active": True
    }

    try:

        student = create_student(
            db,
            student_data
        )

    except IntegrityError:

        db.rollback()
        photo_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=409,
            detail="Roll number or email already registered"
        )

    except Exception:

        db.rollback()
        photo_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Student registration failed"
        )

    # 8. Return registration confirmation

    return {
        "message": "Student registered successfully",
        "student": student
    }


# GET all registered students

@router.get(
    "",
    response_model=StudentListResponse
)
def list_students(

    search: str | None = None,

    department: str | None = None,

    division: str | None = None,

    skip: int = 0,

    limit: int = 100,

    db: Session = Depends(get_db)

):

    if skip < 0:
        raise HTTPException(
            status_code=422,
            detail="Skip cannot be negative"
        )

    if limit < 1 or limit > 100:
        raise HTTPException(
            status_code=422,
            detail="Limit must be between 1 and 100"
        )

    students = get_students(
        db=db,
        search=search,
        department=department,
        division=division,
        skip=skip,
        limit=limit
    )

    total = count_students(
    db,
    search=search,
    department=department,
    division=division)

    return {
        "total": total,

        "students": [
            {
                "id": student.id,
                "full_name": student.full_name,
                "roll_number": student.roll_number,
                "email": student.email,
                "department": student.department,
                "academic_year": student.academic_year,
                "division": student.division,
                "is_active": student.is_active,
                "created_at": student.created_at,
                "photo_url": (
                    f"/api/students/{student.id}/photo"
                )
            }
            for student in students
        ]
    }


# GET individual student photograph

@router.get("/{student_id}/photo")
def get_student_photo(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id,
        Student.is_active == True
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    app_directory = Path(__file__).resolve().parents[1]

    photo_path = (
        app_directory / student.photo_path
    ).resolve()

    # Prevent paths outside the upload directory
    upload_directory = (
        app_directory / "uploads" / "student_photos"
    ).resolve()

    if not photo_path.is_relative_to(upload_directory):
        raise HTTPException(
            status_code=400,
            detail="Invalid photograph path"
        )

    if not photo_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Student photograph not found"
        )

    return FileResponse(
        path=photo_path,
        media_type=(
            "image/png"
            if photo_path.suffix.lower() == ".png"
            else "image/jpeg"
        )
    )
