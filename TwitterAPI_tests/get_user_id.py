

import os
import requests

BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
BASE_URL = "https://api.x.com/2"

def get_user_id(username):
    url = f"{BASE_URL}/users/by/username/{username}"
    headers = {"Authorization": f"Bearer {BEARER_TOKEN}"}
    response = requests.get(url, headers=headers)
    if response.status_code != 200:
        print("Error:", response.status_code, response.text)
        return None
    data = response.json()
    return data["data"]["id"]

if __name__ == "__main__":
    username = input("Enter your Twitter username (without @): ").strip()
    user_id = get_user_id(username)
    if user_id:
        print(f"\n✅ Your Twitter user ID is: {user_id}")
    else:
        print("❌ Could not fetch user ID.")