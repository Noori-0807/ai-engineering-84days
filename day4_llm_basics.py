import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# .env nundi GEMINI_API_KEY load avuthundi
load_dotenv()

# Gemini client initialize cheyadam
client = genai.Client()

def ask_ai(prompt: str, system_role: str, temp: float = 0.2) -> str:
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_role,
            temperature=temp,
        ),
    )
    return response.text

if __name__ == "__main__":
    user_question = "Explain REST API in simple terms."

    print("--- 1. Interviewer Mode (Temp: 0.1) ---")
    ans1 = ask_ai(
        prompt=user_question,
        system_role="You are a senior software engineer. Explain strictly in 2 crisp bullet points.",
        temp=0.1
    )
    print(ans1)

    print("\n--- 2. Creative Mode (Temp: 1.0) ---")
    ans2 = ask_ai(
        prompt=user_question,
        system_role="Explain technical concepts using a funny restaurant waiter analogy in 3 lines.",
        temp=1.0
    )
    print(ans2)