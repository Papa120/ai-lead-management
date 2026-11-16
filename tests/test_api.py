
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "python")
)

from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

SAMPLE_ENQUIRY = {
    "name": "John Smith",
    "email": "john@example.com",
    "message": "I would like to improve my business English.",
    "phone": "01012345678",
    "preferred_course": "Business English",
    "english_level": "Intermediate",
    "learning_goal": "Improve workplace communication",
    "preferred_schedule": "Weekday evenings",
    "source": "google_form",
}


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_process_enquiry():
    response = client.post(
        "/process-enquiry",
        json=SAMPLE_ENQUIRY,
    )

    assert response.status_code == 201
    assert response.json()["status"] == "received"


def test_analyze_enquiry(monkeypatch):
    expected_analysis = {
        "category": "Business English",
        "intent": "Course enquiry",
        "priority": "high",
        "recommended_course": "Business English",
        "summary": "Student wants to improve workplace communication.",
        "reply_draft": "Hello John, thank you for your enquiry.",
    }

    def mock_analyze(enquiry):
        return expected_analysis

    monkeypatch.setattr(
        main,
        "analyze_enquiry",
        mock_analyze,
    )

    response = client.post(
        "/analyze-enquiry",
        json=SAMPLE_ENQUIRY,
    )

    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["analysis"] == expected_analysis


def test_analyze_enquiry_ollama_unavailable(monkeypatch):
    def mock_analyze(enquiry):
        raise RuntimeError("Cannot connect to Ollama.")

    monkeypatch.setattr(
        main,
        "analyze_enquiry",
        mock_analyze,
    )

    response = client.post(
        "/analyze-enquiry",
        json=SAMPLE_ENQUIRY,
    )

    assert response.status_code == 503
