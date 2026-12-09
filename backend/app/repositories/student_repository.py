
from sqlalchemy.orm import Session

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
