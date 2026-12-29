
import os
from pathlib import Path
import secrets
from fastapi import Request
from fastapi.templating import Jinja2Templates

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from approval_models import ReviewDecision
from ai_service import analyze_enquiry
from validator import StudentEnquiry
from n8n_service import get_student_by_review_token

# Locate project root and load environment variables
PROJECT_ROOT = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(
    directory=str(PROJECT_ROOT / "python" / "templates")
)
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
        review_token = secrets.token_urlsafe(32)

        return {
            "status": "success",
            "student": enquiry.name,
            "analysis": analysis,
            "review_token": review_token
        }

    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=str(error),
        ) from error
@app.get("/review/demo")
async def review_demo(request: Request):

    student = {
        "name": "Alex Kim",
        "email": "alex@example.com",
        "course": "Business English",
        "priority": "medium",
        "summary": (
            "The student wants to improve business English "
            "for international meetings and presentations."
        ),
        "reply_draft": (
            "Dear Alex,\n\n"
            "Thank you for contacting our academy!\n\n"
            "Based on your learning goals, Business English "
            "could be a suitable option for you.\n\n"
            "Could you tell us a little more about your "
            "preferred schedule?\n\n"
            "Best regards,\n"
            "Academy Team"
        )
    }

    return templates.TemplateResponse(
        request=request,
        name="review.html",
        context={"student": student}
    )


@app.get("/review/{review_token}")
async def review_student(request: Request, review_token: str):
    try:
        student_data = get_student_by_review_token(review_token)

        if not student_data:
            raise HTTPException(
                status_code=404,
                detail="Student enquiry not found."
            )

        # Map Google Sheets columns to the review page fields
        student = {
            "name": student_data.get("Full name", ""),
            "email": student_data.get("Email address", ""),
            "course": (
                student_data.get("Recommended Course")
                or student_data.get("Course interest", "")
            ),
            "priority": student_data.get("AI Priority", ""),
            "summary": student_data.get("AI Summary", ""),
            "reply_draft": student_data.get("AI Reply Draft", ""),
        }

        return templates.TemplateResponse(
            request=request,
            name="review.html",
            context={"student": student}
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        ) from error
 

@app.post("/review/decision")
def submit_review(decision: ReviewDecision):

    if decision.decision == "APPROVED":
        if not decision.final_reply or not decision.final_reply.strip():
            raise HTTPException(
                status_code=400,
                detail="An approved reply cannot be empty."
            )

        return {
            "status": "approved",
            "message": "Reply approved successfully.",
            "reviewer": decision.reviewer,
            "final_reply": decision.final_reply
        }

    return {
        "status": "rejected",
        "message": "Reply rejected. No email was sent.",
        "reviewer": decision.reviewer
    }
