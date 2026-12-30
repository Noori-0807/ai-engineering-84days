import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

# FastAPI app initialize cheyadam
app = FastAPI(
    title="Noori's AI Engineering API",
    description="Day 8: First FastAPI + Gemini Backend Service",
    version="1.0.0"
)

# 1. Request Body Schema (User pampalsina JSON format)
class ExplainRequest(BaseModel):
    topic: str = Field(..., min_length=2, example="Dependency Injection in Spring Boot")
    level: str = Field(default="beginner", example="interview")

# 2. Response Body Schema (Manam return chese JSON format)
class ExplainResponse(BaseModel):
    topic: str
    level: str
    explanation: str

# Health Check Endpoint (Server alive undo ledo check cheyadaniki)
@app.get("/")
def health_check():
    return {"status": "online", "message": "AI Backend Server is running!"}

# Main AI Endpoint (POST request)
@app.post("/explain", response_model=ExplainResponse)
def explain_concept(req: ExplainRequest):
    try:
        system_prompt = (
            f"You are an expert tech mentor. Explain the given topic for a '{req.level}' audience "
            "in 3 crisp bullet points."
        )
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=req.topic,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                temperature=0.2,
            ),
        )
        return ExplainResponse(
            topic=req.topic,
            level=req.level,
            explanation=response.text.strip(),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI generation failed: {str(e)}")