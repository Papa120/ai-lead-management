
import os
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status

from ai_service import analyze_enquiry
from validator import StudentEnquiry

# Locate project root and load environment variables
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

APP_ENV = os.getenv("APP_ENV", "development")

app = FastAPI(
    title="AI Lead Management API",
    description="Backend API for student enquiry processing",
    version="1.0.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "ai-lead-management-api",
        "environment": APP_ENV,
        "message": "API is running successfully",
    }


@app.post("/process-enquiry", status_code=status.HTTP_201_CREATED)
def process_enquiry(enquiry: StudentEnquiry):
    return {
        "status": "received",
        "message": "Student enquiry received successfully",
        "enquiry": enquiry,
    }


@app.post("/analyze-enquiry")
def analyze_student_enquiry(enquiry: StudentEnquiry):
    try:
        enquiry_data = enquiry.model_dump()
        analysis = analyze_enquiry(enquiry_data)

        return {
            "status": "success",
            "student": enquiry.name,
            "analysis": analysis,
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error
