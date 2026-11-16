# User Guide — AI Lead Management System

## 1. Overview

This guide explains how to set up and run the AI Lead Management System.

The system uses Google Forms, Google Sheets, n8n, FastAPI, and Ollama to automate student enquiry processing and AI analysis.

## 2. Prerequisites

- Python 3.10+
- Git
- Ollama
- n8n
- Google account with Forms and Sheets access

## 3. Installation

Clone the repository:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ai-lead-management
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r python/requirements.txt
```

## 4. Environment Configuration

Create your local environment file:

```bash
cp .env.example .env
```

Configure the required settings in `.env`, including:

- Application environment
- API host and port
- Ollama URL
- Ollama model

Never commit `.env` or expose credentials publicly.

## 5. Start the AI Service and API

Download the configured Ollama model. For example:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running, then start the FastAPI backend:

```bash
./start.sh
```

Access the API:

- Health check: http://127.0.0.1:8000/health
- API documentation: http://127.0.0.1:8000/docs

## 6. Google Forms and n8n Setup

1. Create a Google Form to collect student enquiries.
2. Link the form to a Google Spreadsheet.
3. Configure the n8n Google Sheets Trigger to detect new rows.
4. Connect the trigger to the FastAPI request and Google Sheets update nodes.
5. Activate or publish the workflow.

New form submissions can then trigger the AI analysis workflow automatically.

## 7. Running Tests

From the project root:

```bash
pytest -v
```

## 8. Troubleshooting

| Problem | What to check |
|---|---|
| API won't start | Dependencies, environment variables and port |
| Ollama connection error | Ollama service and model availability |
| AI analysis fails | API logs and AI response |
| Google Sheets not updating | n8n credentials and column mappings |
| Workflow not triggering | Google Sheets Trigger configuration and workflow activation |

## 9. Current Limitations

- Requires a running Ollama instance.
- Requires an active n8n workflow.
- AI replies are generated as drafts, not sent automatically.
- Human approval and follow-up automation are planned.
- Not yet configured for production deployment.
