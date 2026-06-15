from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
pyrefly: ignore [missing-import]
from pydantic import BaseModel
from typing import Optional
import uuid
import os

from bot_service import UIUAdmissionBot

app = FastAPI()
bot = UIUAdmissionBot()

# Ensure static directory exists
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

@app.get("/", response_class=HTMLResponse)
async def get_frontend():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    session_id = req.session_id if req.session_id else str(uuid.uuid4())
    response = bot.find_answer(req.message, session_id)
    return response

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
