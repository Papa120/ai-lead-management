#!/bin/bash

# Move to the project directory
cd "$(dirname "$0")"

# Activate Python virtual environment
source .venv/bin/activate

# Load environment variables
set -a
source .env
set +a

# Start FastAPI using Uvicorn
uvicorn main:app \
    --app-dir python \
    --host "$PYTHON_HOST" \
    --port "$PYTHON_PORT" \
    --reload
