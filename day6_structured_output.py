import os
import json
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

# 1. Manaki kavalsina exact JSON structure define cheyadam
class JobAnalysis(BaseModel):
    role_title: str = Field(description="Job role name")
    experience_years: int = Field(description="Minimum years of experience required, 0 if fresher")
    must_have_skills: list[str] = Field(description="Core technical skills required")
    good_to_have_skills: list[str] = Field(description="Bonus or optional skills")
    is_remote: bool = Field(description="True if remote/WFH is mentioned, else False")
    match_tip: str = Field(description="One crisp tip for a 3rd year CS student applying to this role")

def analyze_job_post(raw_jd: str) -> dict:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"Extract structured job details from this posting:\n\n{raw_jd}",
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=JobAnalysis,
            temperature=0.1,
        ),
    )
    # 100% valid JSON string vastundi, direct ga Python dict ga convert cheyochu
    return json.loads(response.text)

if __name__ == "__main__":
    sample_jd = """
    Hiring Backend & AI Intern (Remote)!
    We are looking for a 2027/2028 graduate strong in Python or Java, REST APIs, and SQL.
    Experience with LLM APIs, FastAPI, or Docker is a huge plus. No prior full-time experience needed.
    Build real-world AI agents with our engineering team!
    """

    structured_data = analyze_job_post(sample_jd)

    # JSON file lo save cheyadam
    with open("parsed_job.json", "w", encoding="utf-8") as f:
        json.dump(structured_data, f, indent=4)

    print("Extracted Structured JSON:\n")
    print(json.dumps(structured_data, indent=2))
    print(f"\nMust-Have Skills Count: {len(structured_data['must_have_skills'])}")