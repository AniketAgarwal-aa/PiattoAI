#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

echo "Starting PiattoAI Backend (FastAPI on port 8000)..."
(cd "$ROOT_DIR/backend" && "$ROOT_DIR/.venv/bin/uvicorn" app.main:app --host 127.0.0.1 --port 8000) &
BACKEND_PID=$!

echo "Starting PiattoAI Frontend (Vite on port 5173)..."
(cd "$ROOT_DIR/frontend" && pnpm dev) &
FRONTEND_PID=$!

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null || true" EXIT INT TERM
wait
