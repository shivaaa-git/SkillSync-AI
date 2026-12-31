#!/bin/bash
# Local dev helper for SkillSync-AI backend (:8000) and frontend (:5173)

echo "Clearing ports 5173 and 8000..."
lsof -i :5173 -t | xargs kill -9 2>/dev/null || true
lsof -i :8000 -t | xargs kill -9 2>/dev/null || true

echo "Starting FastAPI backend on port 8000..."
cd "$(dirname "$0")/backend"
if [ -d "venv" ]; then
    source venv/bin/activate
fi
uvicorn main:app --reload --port 8000 &
BACKEND_PID=$!

echo "Starting Vite frontend on port 5173..."
cd "../frontend"
npm run dev -- --port 5173 &
FRONTEND_PID=$!

echo "SkillSync-AI running: http://localhost:5173 (API: http://localhost:8000)"

trap "kill $BACKEND_PID $FRONTEND_PID 2>/dev/null || true" EXIT
wait
