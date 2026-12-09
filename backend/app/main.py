from contextlib import asynccontextmanager

from app.database import Base, engine
from app.models.student import Student
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import HTTPException
from app.database import check_database_connection
from app.api.students import router as students_router

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create database tables
    Base.metadata.create_all(bind=engine)

    yield
    
app = FastAPI(
    title="GroupFace API",
    description="Group Face Authentication and Attendance System",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(students_router)

# Allow requests from the React development server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to GroupFace API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "GroupFace"
    }


from fastapi import HTTPException

@app.get("/health/db")
def database_health_check():

    try:
        check_database_connection()

        return {
            "status": "connected",
            "database": "PostgreSQL"
        }

    except Exception:
        raise HTTPException(
            status_code=503,
            detail="Database connection failed"
        )
        
        
#pip install opencv-python numpy python-multipart email-validator