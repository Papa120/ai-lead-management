
# System Architecture

## 1. Overview

The AI Lead Management System automates the collection, processing, analysis, and storage of student enquiries.

It combines workflow automation, a Python backend, input validation, and a locally hosted Large Language Model (LLM).

The system is designed for English academies and small service businesses that receive customer enquiries through online forms.

## 2. Architecture Diagram

```text
                 STUDENT
                    |
                    v
              Google Forms
                    |
                    v
              Google Sheets
             (New Response Row)
                    |
                    v
             n8n Sheets Trigger
                    |
                    v
              FastAPI Backend
                    |
                    v
             Pydantic Validation
                    |
                    v
                AI Service
                    |
                    v
              Ollama Local LLM
                    |
                    v
             Structured JSON
                    |
                    v
              n8n Workflow
                    |
                    v
               Google Sheets
             (AI Analysis Saved)
```

## 3. System Components

### 3.1 Google Forms — Lead Collection

Google Forms provides the interface through which students submit their enquiries.

Information may include:

- Student name
- Email address
- Phone number
- Preferred course
- English level
- Learning goals
- Preferred schedule
- Additional message

When a student submits the form, Google Forms automatically records the response in its linked Google Spreadsheet.

### 3.2 Google Sheets — Data Storage

Google Sheets acts as the initial lead database.

It stores:

- Original student enquiry information
- AI-generated category
- Student intent
- Priority level
- Recommended course
- Enquiry summary
- Suggested reply

The AI analysis is written back to the corresponding enquiry row.

### 3.3 n8n — Workflow Automation

n8n coordinates communication between Google Sheets, FastAPI, Ollama, and Google Sheets.

The Google Sheets Trigger monitors the response spreadsheet for newly added rows.

When a new response is detected, the workflow:

1. Retrieves the enquiry information.
2. Sends the data to the FastAPI backend.
3. Receives the AI analysis.
4. Updates the corresponding Google Sheets row.

The workflow must be active or published for automatic execution.

### 3.4 FastAPI — Backend API

FastAPI provides the backend endpoints used by the automation workflow.

Current endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Check API availability |
| POST | `/process-enquiry` | Validate and receive an enquiry |
| POST | `/analyze-enquiry` | Generate AI analysis |

The backend receives enquiry information, validates it, and passes valid data to the AI service.

### 3.5 Pydantic — Data Validation

Pydantic validates incoming student enquiry data before AI processing.

Validation includes:

- Required student name
- Valid email address
- Minimum and maximum text lengths
- Optional enquiry fields
- Whitespace normalization

Invalid submissions are rejected before reaching the AI service.

### 3.6 Ollama — Local AI Processing

Ollama hosts the language model locally.

The AI service sends the student enquiry to the configured model and requests structured JSON output.

The AI analysis includes:

- `category`
- `intent`
- `priority`
- `recommended_course`
- `summary`
- `reply_draft`

The model is instructed to use only the supplied enquiry information and avoid inventing prices, schedules, availability, or academy policies.

### 3.7 AI Service — Analysis Processing

The Python AI service:

1. Receives validated enquiry data.
2. Constructs the AI prompt.
3. Sends the request to Ollama.
4. Parses the JSON response.
5. Checks that required fields are present.
6. Validates the priority value.
7. Returns structured analysis to FastAPI.

## 4. Data Flow

The complete processing sequence is:

1. A student submits a Google Form.
2. Google Forms creates a new response row in Google Sheets.
3. The n8n Google Sheets Trigger detects the new row.
4. n8n sends the enquiry to FastAPI.
5. FastAPI validates the enquiry using Pydantic.
6. The AI service sends the enquiry to Ollama.
7. Ollama generates structured AI analysis.
8. FastAPI returns the analysis as JSON.
9. n8n receives the response.
10. n8n updates the original Google Sheets row with the AI analysis.

## 5. Human-in-the-Loop Design (Planned)

Human approval is not yet implemented in the current prototype.

The planned extension will introduce a human review stage before any AI-generated reply is sent.

The intended workflow is:

```text
AI Analysis
     |
     v
Reply Draft Generated
     |
     v
Staff Review
     |
     v
Approve / Reject / Edit
     |
     v
Approved Reply Sent
     |
     v
Lead Status Updated
```

This approach ensures that AI-generated responses are reviewed by a staff member before delivery.

## 6. Error Handling

The current backend includes basic error handling for:

- Ollama connection failures
- Ollama request timeouts
- Invalid AI responses
- Missing required AI response fields
- Invalid priority values

FastAPI returns an appropriate error response when AI processing cannot be completed.

Further improvements are planned for workflow retries, logging, and failure notifications.

## 7. Security Considerations

Current security considerations include:

- Environment variables are stored in a local `.env` file.
- `.env` must not be committed to GitHub.
- API credentials must not be exposed in workflow exports.
- Real student personal information should not be included in public demonstrations.

Authentication, production access controls, and secure deployment remain future improvements.

## 8. Current Limitations

The current prototype:

- Depends on a running Ollama instance.
- Requires the n8n workflow to be active for automatic triggering.
- Uses Google Sheets as its initial data store.
- Generates reply drafts but does not send them automatically.
- Does not yet implement human approval.
- Is not yet configured for production deployment.

## 9. Planned Improvements

- Human approval and reply editing.
- Automated email delivery after approval.
- Lead status management.
- Follow-up reminders.
- Workflow retries and monitoring.
- Production deployment.
- Improved authentication and access control.
