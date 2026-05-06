# AI Chatbot

Minimal full-stack AI chat app using FastAPI + OpenAI + vanilla HTML/CSS/JS.

## Project structure

- `backend/`
  - `app.py`: FastAPI application startup
  - `routes/chat.py`: `/api/chat` route
  - `services/ai_service.py`: AI calling logic
  - `models/schemas.py`: request/response models
  - `config.py`: settings from .env
  - `requirements.txt`: Python deps
- `frontend/`
  - `index.html`: UI
  - `style.css`: styles
  - `script.js`: fetch-based API client
- `.env`: local OpenAI key
- `run.sh`/`run.bat`: start commands

## Quick start

1. Install dependencies:
   ```bash
   python -m pip install --upgrade pip
   pip install -r backend/requirements.txt
   ```

2. Add `.env` with:
   ```ini
   OPENAI_API_KEY=your_openai_api_key_here
   ```

3. Run server:
   - Linux/macOS: `./run.sh`
   - Windows: `run.bat`

4. Open UI:
   - static `frontend/index.html` in browser, or use a local server.

## API

POST `/api/chat`

Request body:
```json
{
  "prompt": "Hello",
  "history": [{ "role": "user", "content": "Hi" }]
}
```

Response:
```json
{ "reply": "..." }
```

## Notes
- If `OPENAI_API_KEY` is missing, service returns a local echo fallback.
- Put `.env` in root, as `.gitignore` excludes env files.

## Deploy (Netlify + hosted FastAPI)
1. Deploy `backend/` to a Python host (Render/Railway/Fly/etc.).
2. Set backend `.env` with:
   ```ini
   OPENAI_API_KEY=your_openai_api_key_here
   FRONTEND_ORIGINS=https://your-netlify-site.netlify.app
   ```
3. In root `netlify.toml`, replace:
   ```toml
   to = "https://YOUR-BACKEND-DOMAIN/api/:splat"
   ```
   with your real backend URL.
4. Redeploy Netlify.
