from fastapi import FastAPI, Request
import json
from datetime import datetime

app = FastAPI()

LOG_FILE = "requests.jsonl"

@app.post("/ping")
async def ping(request: Request):
    data = await request.json()
    idea = data.get("idea", "")

    response = {"status": "success",
                "message": "Idea received",
                "processed_idea": idea.upper()
                }

    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "request": data,
        "response": response
    }
    with open(LOG_FILE, "a") as log:
        log.write(json.dumps(log_entry) + "\n")

    return response