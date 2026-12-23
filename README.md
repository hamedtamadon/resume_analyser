# resume_analyser

Local web app that scores a resume against a job description using the Gemini API.
See `AGENTS.md` for architecture and conventions.

## Local development

### Backend (FastAPI)

```bash
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env    # then set GEMINI_API_KEY
uvicorn main:app --reload
```

Runs on http://localhost:8000.

### Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

Runs on http://localhost:5173.

### Smoke test

Open the frontend and click **Ping Gemini**. It calls `GET /api/ping-gemini`, which sends a
hardcoded prompt to Gemini and shows the reply. If the key is missing or the call fails, the
endpoint returns `502` with an error message.
