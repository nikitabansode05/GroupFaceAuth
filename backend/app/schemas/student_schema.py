from datetime import datetime
from pydantic import BaseModel, ConfigDict

class StudentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    roll_number: str
    email: str | None
    department: str
    academic_year: int
    division: str
    is_active: bool
    created_at: datetime
    photo_url: str | None = None

class StudentRegistrationResponse(BaseModel):
    message: str
    student: StudentResponse

class StudentListResponse(BaseModel):
    total: int
    students: list[StudentResponse]