import os, time
from collections import defaultdict
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import anthropic

app = FastAPI()
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from the environment
MODEL = os.environ.get("CLAUDE_MODEL", "claude-sonnet-5-5")
LIMIT, WINDOW = 40, 3600  # requests per IP per hour
hits = defaultdict(list)

class Req(BaseModel):
    prompt: str

@app.post("/api/generate")
def generate(body: Req, request: Request):
    ip = request.client.host
    now = time.time()
    hits[ip] = [t for t in hits[ip] if now - t < WINDOW]
    if len(hits[ip]) >= LIMIT:
        raise HTTPException(429, "Too many requests, try again later")
    hits[ip].append(now)
    if len(body.prompt) > 20000:
        raise HTTPException(400, "Prompt too long")
    msg = client.messages.create(
        model=MODEL, max_tokens=4000,
        messages=[{"role": "user", "content": body.prompt}],
    )
    return {"text": "".join(b.text for b in msg.content if b.type == "text")}

app.mount("/", StaticFiles(directory=".", html=True), name="site")
