# This code handles incoming requests as ideas, then logs them, and returns a JSON response

from fastapi import FastAPI, Request
import json
from datetime import datetime

# Create the FastAPI app instance
app = FastAPI()

# The file where logs will be saved
LOG_FILE = "requests.jsonl"


# Define the /ping endpoint that accepts POST requests
@app.post("/ping")
async def ping(request: Request):
    """
        Get the JSON data sent by the frontend (e.g., {"idea": "<user's text>"})
        Extract the 'idea' field from the JSON, default to empty string if missing
        Create a hardcoded JSON response with the idea converted to uppercase

        :param request: Request
        :return: response
    """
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

    # Append the log entry to requests.jsonl
    with open(LOG_FILE, "a") as log:
        log.write(json.dumps(log_entry) + "\n")

    return response