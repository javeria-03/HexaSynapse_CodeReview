from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
import json
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

class CodeRequest(BaseModel):
    code: str
    language: str


@app.post("/review")
async def review_code(data: CodeRequest):

    prompt = f"""
You are a senior software engineer performing a professional code review.

Respond ONLY in valid JSON format like this:

{{
  "quality": "...",
  "bugs": "...",
  "performance": "...",
  "security": "...",
  "best_practices": "...",
  "optimized_code": "...",
  "score": number
}}

Analyze the following code carefully.

Language: {data.language}

Code:
{data.code}
"""

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

    body = {
        "contents": [
            {
                "parts": [{"text": prompt}]
            }
        ]
    }

    response = requests.post(url, json=body)
    result = response.json()

    try:
        output_text = result["candidates"][0]["content"]["parts"][0]["text"]
        parsed_json = json.loads(output_text)
        return parsed_json
    except Exception as e:
        return {
            "quality": "Parsing failed",
            "bugs": "Parsing failed",
            "performance": "Parsing failed",
            "security": "Parsing failed",
            "best_practices": "Parsing failed",
            "optimized_code": "Parsing failed",
            "score": 0
        }
