import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL_ID = "gemini-2.5-flash"

def count_prompt_tokens(text: str) -> int:
    # API ki pampakamunde exact ga enni tokens avuthayo check chestundi
    token_info = client.models.count_tokens(
        model=MODEL_ID,
        contents=text,
    )
    return token_info.total_tokens

def run_experiment(name: str, prompt: str) -> None:
    tokens = count_prompt_tokens(prompt)
    print(f"\n{'='*45}")
    print(f"Technique: {name} | Input Tokens: {tokens}")
    print(f"{'='*45}")

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.1),
    )
    print(response.text.strip())

if __name__ == "__main__":
    # 1. Zero-Shot Prompt (Direct ask - fewer tokens)
    zero_shot = """
    Extract the bug severity and affected module from this ticket:
    Ticket: 'Payment gateway times out when applying discount coupon on checkout.'
    """

    # 2. Few-Shot Prompt (Examples ichi exact output format lock cheyadam)
    few_shot = """
    Extract severity and module in exact format: [SEVERITY] | Module: <name>

    Ticket: 'Profile picture upload fails for PNG files.'
    Output: [LOW] | Module: User Profile

    Ticket: 'Database connection drops during login, blocking all users.'
    Output: [CRITICAL] | Module: Authentication

    Ticket: 'Payment gateway times out when applying discount coupon on checkout.'
    Output:
    """

    # 3. Chain-of-Thought (CoT) Prompt (Step-by-step reasoning)
    cot_prompt = """
    Analyze this bug ticket by thinking step-by-step:
    1. Identify what is failing.
    2. Assess business/revenue impact.
    3. Decide final severity (LOW, MEDIUM, HIGH, CRITICAL) and affected module.

    Ticket: 'Payment gateway times out wpython day3_prompting.pyhen applying discount coupon on checkout.'
    """

    run_experiment("1. Zero-Shot", zero_shot)
    run_experiment("2. Few-Shot", few_shot)
    run_experiment("3. Chain-of-Thought", cot_prompt)