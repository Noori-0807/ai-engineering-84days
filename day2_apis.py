import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

APP_NAME = os.getenv("APP_NAME")
API_URL = os.getenv("API_URL")

def fetch_user_posts(url: str, target_user_id: int) -> list:
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            all_posts = response.json()
            return [post for post in all_posts if post["userId"] == target_user_id]
        else:
            print(f"API Error: Status code {response.status_code}")
            return []
    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return []

if __name__ == "__main__":
    print(f"Running {APP_NAME}...")
    user_posts = fetch_user_posts(API_URL, target_user_id=1)

    with open("api_posts.json", "w", encoding="utf-8") as file:
        json.dump(user_posts, file, indent=4)

    print(f"Saved {len(user_posts)} posts to api_posts.json!")