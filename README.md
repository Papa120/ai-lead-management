# AI Lead Management System

An AI-powered lead capture and analysis system designed for English academies and small service businesses.

The system collects student enquiries, validates submitted information, uses a local AI model to analyze each enquiry, and stores the results in Google Sheets through an n8n workflow.

The goal is to help businesses organize incoming leads, understand customer needs, and prepare faster, more relevant responses.

## Project Status

**Working prototype — core lead capture and AI analysis implemented.**

### Implemented Features

- Student enquiry collection through Google Forms.
- Workflow orchestration using n8n.
- FastAPI backend for enquiry processing.
- Input validation using Pydantic.
- AI-powered enquiry analysis using Ollama.
- Structured JSON responses from the AI model.
- Storage of enquiry information and AI analysis in Google Sheets.
- API tests.

### Planned Features

- Human review and approval of AI-generated replies.
- Approval and rejection workflow.
- Sending replies after staff approval.
- Automatic lead status updates.
- Follow-up reminders and tracking.

These planned features are not yet implemented.

## How It Works

1. A student submits an enquiry through Google Forms.
2. n8n receives the submitted information.
3. The enquiry is sent to the FastAPI backend.
4. FastAPI validates the submitted data.
5. The AI service sends the enquiry to a local Ollama model.
6. The AI returns structured analysis, including:
   - Enquiry category
   - Student intent
   - Priority level
   - Recommended course
   - Enquiry summary
   - Suggested reply
7. n8n saves the enquiry and AI analysis in Google Sheets.

## Architecture

```text
Google Forms
     |
     v
    n8n
     |
     v
 FastAPI Backend
     |
     v
 Input Validation
     |
     v
  AI Service
     |
     v
 Ollama (Local LLM)
     |
     v
 Structured JSON Analysis
     |
     v
    n8n
     |
     v
 Google Sheets
```

## Technology Stack

| Component | Technology |
|---|---|
| Workflow automation | n8n |
| Backend API | Python, FastAPI |
| Data validation | Pydantic |
| AI model runtime | Ollama |
| Language model | Qwen 2.5 |
| Data storage | Google Sheets |
| Lead collection | Google Forms |
| API testing | Pytest |

## Project Structure

```text
ai-lead-management/
├── documentation/
│   ├── architecture.md
│   └── user-guide.md
├── n8n/
├── prompts/
│   ├── classification.txt
│   └── reply-generation.txt
├── python/
│   ├── ai_service.py
│   ├── main.py
│   ├── validator.py
│   └── requirements.txt
├── tests/
│   ├── sample-enquiries.json
│   └── test_api.py
├── .env.example
├── .gitignore
├── README.md
└── start.sh
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Ollama installed and running
- n8n
- Google account for Forms and Sheets

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ai-lead-management
```

### 2. Create and Activate a Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r python/requirements.txt
```

### 4. Configure Environment Variables

```bash
cp .env.example .env
```

Configure your local environment variables in `.env`, including the Ollama connection settings and API host and port.

Never commit your `.env` file or expose API keys and credentials.

### 5. Start Ollama

Make sure Ollama is running and the configured model is available locally.

For example:

```bash
ollama pull qwen2.5:3b
```

### 6. Start the FastAPI Backend

```bash
chmod +x start.sh
./start.sh
```

The API should be available at:

- Health check: http://127.0.0.1:8000/health
- Interactive API documentation: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/process-enquiry` | Validate and receive a student enquiry |
| POST | `/analyze-enquiry` | Analyze an enquiry using the AI service |

## Running Tests

From the project root:

```bash
pytest -v
```

## Current Limitations

- The AI service currently depends on a locally running Ollama instance.
- AI-generated replies are suggestions, not automatically sent messages.
- Human approval and reply delivery workflows are planned.
- The prototype is not yet configured for production deployment.
- Do not use real student personal information in public demonstrations.

## Roadmap

- [x] Enquiry validation through FastAPI.
- [x] Local AI-powered enquiry analysis.
- [x] Structured JSON output.
- [x] n8n integration with Google Forms and Google Sheets.
- [x] API tests.
- [ ] Human approval workflow.
- [ ] Approved reply delivery.
- [ ] Automatic lead status management.
- [ ] Follow-up automation.
- [ ] Production deployment and security improvements.

## Purpose

This project demonstrates how AI and workflow automation can help small businesses improve lead management, reduce repetitive administrative work, and respond to customer enquiries more efficiently.
