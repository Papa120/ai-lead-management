
import os
import requests


def get_student_by_review_token(review_token: str) -> dict:
    """
    Retrieve a student enquiry from Google Sheets
    through the n8n webhook using its review token.
    """

    webhook_url = os.getenv("N8N_GET_STUDENT_WEBHOOK_URL")

    if not webhook_url:
        raise RuntimeError("n8n webhook URL is not configured.")

    try:
        response = requests.get(
            webhook_url,
            params={"review_token": review_token},
            timeout=15,
        )

        response.raise_for_status()

        student = response.json()

        if not student:
            raise ValueError("No student found for this review token.")

        return student

    except requests.RequestException as error:
        raise RuntimeError(
            f"Could not retrieve student information from n8n: {error}"
        ) from error
