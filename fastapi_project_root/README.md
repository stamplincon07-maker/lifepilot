# FastAPI Daily Briefing API

This is a simple FastAPI app that generates a daily briefing using OpenAI.

## Setup

1. Install dependencies:
```
pip install -r requirements.txt
```

2. Create `.env` file based on `.env.example` and add your OpenAI API key.

3. Run the server locally:
```
uvicorn main:app --reload
```

4. Deploy to Render with:
- Build command: pip install -r requirements.txt
- Start command: gunicorn -k uvicorn.workers.UvicornWorker main:app
