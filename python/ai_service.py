
import json
import os

import httpx
from dotenv import load_dotenv

from pathlib import Path

# Load project environment variables
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

OLLAMA_BASE_URL = os.getenv(
    "OLLAMA_BASE_URL",
    "http://localhost:11434"
)

OLLAMA_MODEL = os.getenv(
    "OLLAMA_MODEL",
    "qwen2.5:3b"
)


def analyze_enquiry(enquiry: dict) -> dict:
    """
    Send a student enquiry to Ollama and return structured AI analysis.
    """

    system_prompt = """
    You are an AI assistant working for an English academy.

    Analyze student enquiries and return valid JSON with these fields:

    {
        "category": "string",
        "intent": "string",
        "priority": "low, medium, or high",
        "recommended_course": "string",
        "summary": "string",
        "reply_draft": "string"
    }

    Rules:
    - Base your analysis only on the supplied enquiry.
    - Do not invent prices, schedules, availability, or academy policies.
    - Recommend a course based on the student's stated needs.
    - Priority should reflect the student's apparent interest and urgency.
    - Write a friendly, professional reply.
    - If information is missing, ask a relevant follow-up question.
    - Return JSON only.
    """

    user_prompt = f"""
    Analyze this student enquiry:

    {json.dumps(enquiry, ensure_ascii=False, indent=2)}
    """

    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0.2,
            "num_ctx": 2048
        }
    }

    try:
        response = httpx.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            timeout=180.0
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"Ollama error {response.status_code}: {response.text}"
    )

        result = response.json()
        ai_content = result["message"]["content"]

        analysis = json.loads(ai_content)
        

        required_fields = [
            "category",
            "intent",
            "priority",
            "recommended_course",
            "summary",
            "reply_draft"
        ]

        for field in required_fields:
            if field not in analysis:
                raise ValueError(
                    f"AI response is missing required field: {field}"
                )

        if analysis["priority"].lower() not in [
            "low", "medium", "high"
        ]:
            raise ValueError("AI returned an invalid priority.")

        return analysis

    except httpx.ConnectError as error:
        raise RuntimeError(
            "Cannot connect to Ollama. Make sure Ollama is running."
        ) from error

    except httpx.TimeoutException as error:
        raise RuntimeError(
            "Ollama took too long to respond."
        ) from error

    except (KeyError, json.JSONDecodeError) as error:
        raise RuntimeError(
            "Ollama returned an invalid response."
        ) from error
