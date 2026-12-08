
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import check_database_connection

app = FastAPI(
    title="GroupFace API",
    description="Group Face Authentication and Attendance System",
    version="1.0.0"
)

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


@app.get("/health/db")
def database_health_check():
    try:
        check_database_connection()

        return {
            "status": "connected",
            "database": "PostgreSQL"
        }

    except Exception as exception:
        return {
            "status": "disconnected",
            "error": str(exception)
        }
