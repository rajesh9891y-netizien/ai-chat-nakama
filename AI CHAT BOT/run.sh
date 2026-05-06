#!/usr/bin/env bash
cd "$(dirname "$0")"
python -m uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload
