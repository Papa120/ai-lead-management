from pydantic import BaseModel, EmailStr, Field


class StudentEnquiry(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    message: str = Field(min_length=5, max_length=3000)

    phone: str | None = None
    preferred_course: str | None = None
    english_level: str | None = None
    learning_goal: str | None = None
    preferred_schedule: str | None = None
    source: str = "google_form"

    model_config = {
        "str_strip_whitespace": True
    }
