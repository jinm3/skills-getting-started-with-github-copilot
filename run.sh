#!/usr/bin/env bash
set -euo pipefail

# Start the FastAPI app from the repository root.
uvicorn src.app:app --reload
