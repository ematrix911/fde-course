"""A tiny AI service: POST a question to /ask, get the model's answer back as JSON."""
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from google import genai
from pydantic import BaseModel

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
MODEL = "gemini-3.5-flash-lite"
app = FastAPI(title="FDE Ep 1 service")


class Question(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}


@app.post("/ask")
def ask(body: Question):
    response = client.models.generate_content(model=MODEL, contents=body.question)
    return {"answer": response.text}
