
from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Boolean,
    func
)

from sqlalchemy.dialects.postgresql import JSONB

from app.database import Base

class Student(Base):

    __tablename__ = "students"

    # Primary key
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Student information
    full_name = Column(
        String(120),
        nullable=False
    )

    roll_number = Column(
        String(50),
        unique=True,
        nullable=False,
        index=True
    )

    email = Column(
        String(255),
        unique=True,
        nullable=True
    )

    department = Column(
        String(100),
        nullable=False
    )

    academic_year = Column(
        Integer,
        nullable=False
    )

    division = Column(
        String(20),
        nullable=False
    )

    # Photograph storage location
    photo_path = Column(
        String(500),
        nullable=False
    )

    # Face recognition embedding
    face_embedding = Column(
        JSONB,
        nullable=False
    )

    # Registration status
    is_active = Column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )