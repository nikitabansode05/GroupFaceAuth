
from sqlalchemy.orm import Session

from app.models.student import Student
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app.models.student import Student

def get_student_by_roll_number(
    db: Session,
    roll_number: str
):

    return db.query(Student).filter(
        Student.roll_number == roll_number
    ).first()


def get_student_by_email(
    db: Session,
    email: str
):

    return db.query(Student).filter(
        Student.email == email
    ).first()


def create_student(
    db: Session,
    student_data: dict
):

    student = Student(**student_data)

    db.add(student)

    db.commit()

    db.refresh(student)

    return student


def get_student_by_roll_number(
    db: Session,
    roll_number: str
):
    return db.query(Student).filter(
        Student.roll_number == roll_number
    ).first()


def get_student_by_email(
    db: Session,
    email: str
):
    return db.query(Student).filter(
        Student.email == email
    ).first()


def create_student(
    db: Session,
    student_data: dict
):
    student = Student(**student_data)

    db.add(student)
    db.commit()
    db.refresh(student)

    return student


# Fetch students with optional search and filters
def get_students(
    db: Session,
    search: str | None = None,
    department: str | None = None,
    division: str | None = None,
    skip: int = 0,
    limit: int = 100
):

    query = db.query(Student).filter(
        Student.is_active == True
    )

    if search:
        search_term = f"%{search.strip()}%"

        query = query.filter(
            or_(
                Student.full_name.ilike(search_term),
                Student.roll_number.ilike(search_term)
            )
        )

    if department:
        query = query.filter(
            Student.department == department
        )

    if division:
        query = query.filter(
            Student.division == division
        )

    return (
        query
        .order_by(Student.id.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )


# Count active registered students
def count_students(
    db: Session,
    search: str | None = None,
    department: str | None = None,
    division: str | None = None
):

    query = db.query(Student).filter(
        Student.is_active == True
    )

    if search:
        search_term = f"%{search.strip()}%"

        query = query.filter(
            or_(
                Student.full_name.ilike(search_term),
                Student.roll_number.ilike(search_term)
            )
        )

    if department:
        query = query.filter(
            Student.department == department
        )

    if division:
        query = query.filter(
            Student.division == division
        )

    return query.count()