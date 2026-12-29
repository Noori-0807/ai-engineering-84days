import os
import json
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL_ID = "gemini-2.5-flash"

# 3 different configurations compare cheyadaniki
CONFIGS = [
    {
        "mode": "Concise_Interviewer",
        "system_instruction": "You are a strict tech interviewer. Answer in max 2 bullet points.",
        "temperature": 0.1,
    },
    {
        "mode": "Beginner_Tutor",
        "system_instruction": "Explain to a 1st year student using a simple real-life analogy in 3 lines.",
        "temperature": 0.7,
    },
    {
        "mode": "Code_Architect",
        "system_instruction": "Focus only on system architecture, edge cases, and trade-offs in 3 lines.",
        "temperature": 0.2,
    },
]

def run_benchmark(user_prompt: str) -> list:
    results = []

    for cfg in CONFIGS:
        print(f"Testing mode: {cfg['mode']}...")
        start_time = time.perf_counter()

        try:
            response = client.models.generate_content(
                model=MODEL_ID,
                contents=user_prompt,
                config=types.GenerateContentConfig(
                    system_instruction=cfg["system_instruction"],
                    temperature=cfg["temperature"],
                ),
            )
            latency = round(time.perf_counter() - start_time, 2)
            usage = response.usage_metadata

            results.append({
                "mode": cfg["mode"],
                "temperature": cfg["temperature"],
                "latency_seconds": latency,
                "input_tokens": usage.prompt_token_count,
                "output_tokens": usage.candidates_token_count,
                "response": response.text.strip(),
            })

        except Exception as e:
            results.append({
                "mode": cfg["mode"],
                "error": str(e),
            })

    return results

if __name__ == "__main__":
    prompt = input("Enter a tech concept/question to benchmark: ").strip()
    if not prompt:
        prompt = "Why do we need caching like Redis in backend systems?"

    benchmark_data = run_benchmark(prompt)

    with open("week1_benchmark.json", "w", encoding="utf-8") as f:
        json.dump(benchmark_data, f, indent=4)

    print("\n" + "=" * 50)
    for item in benchmark_data:
        if "error" in item:
            print(f"[{item['mode']}] FAILED: {item['error']}")
        else:
            print(
                f"[{item['mode']}] Latency: {item['latency_seconds']}s | "
                f"Tokens (In/Out): {item['input_tokens']}/{item['output_tokens']}"
            )
            print(f"Output:\n{item['response']}\n" + "-" * 50)

    print("Saved full comparison report to week1_benchmark.json!")