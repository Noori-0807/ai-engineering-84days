import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()

def save_chat_log(chat_session, filename: str = "chat_history.json") -> None:
    # SDK chat history ni readable JSON format lo convert cheyadam
    history_data = []
    for message in chat_session.get_history():
        history_data.append({
            "role": message.role,
            "text": message.parts[0].text
        })
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(history_data, f, indent=4)

def start_chatbot() -> None:
    # Stateful chat session start cheyadam (system instruction tho)
    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=(
                "You are a friendly SDE & AI interview mentor. "
                "Keep answers concise (3-4 lines max) and remember user details."
            ),
            temperature=0.3,
        )
    )

    print("🤖 AI Mentor Ready! (Type 'exit' to quit & save chat)\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "exit":
            save_chat_log(chat)
            print("\n💾 Chat history saved to chat_history.json. Bye!")
            break

        response = chat.send_message(user_input)
        print(f"AI: {response.text}\n")

if __name__ == "__main__":
    start_chatbot()