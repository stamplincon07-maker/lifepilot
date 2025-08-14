from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI()

class BriefingRequest(BaseModel):
    content: dict

@app.post("/daily-briefing")
async def create_briefing(req: BriefingRequest):
    prompt = "Create a daily briefing based on this content:\n" + str(req.content)
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=150,
        )
        briefing_text = response.choices[0].message.content.strip()
        return {"briefing": briefing_text}
    except Exception as e:
        return {"error": str(e)}

@app.get("/")
async def root():
    return {"message": "AI Daily Briefing API is running"}
