import os
import requests

BEARER_TOKEN = os.getenv("TWITTER_BEARER_TOKEN")
BASE_URL = "https://api.x.com/2"

def get_follows(user_id, follow_type="followers", max_results=100):
    url = f"{BASE_URL}/users/{user_id}/{follow_type}"
    headers = {"Authorization": f"Bearer {BEARER_TOKEN}"}
    params = {"max_results": max_results, "user.fields": "name,username,public_metrics"}
    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        print("Error:", response.status_code, response.text)
        return None

    data = response.json()
    return data.get("data", [])

if __name__ == "__main__":
    username = input("Enter your Twitter username (without @): ").strip()

    # Step 1: Get your user ID
    user_id_url = f"{BASE_URL}/users/by/username/{username}"
    headers = {"Authorization": f"Bearer {BEARER_TOKEN}"}
    r = requests.get(user_id_url, headers=headers)
    user_id = r.json()["data"]["id"]

    print(f"\n✅ Found user ID: {user_id}\n")

    # Step 2: Fetch followers
    followers = get_follows(user_id, "followers")
    print(f"👥 Followers count (fetched): {len(followers)}")

    # Step 3: Fetch following
    following = get_follows(user_id, "following")
    print(f"➡️ Following count (fetched): {len(following)}")

    # Step 4: Display a few results
    print("\n--- Sample Followers ---")
    for f in followers[:5]:
        print(f"@{f['username']} - {f['name']}")

    print("\n--- Sample Following ---")
    for f in following[:5]:
        print(f"@{f['username']} - {f['name']}")
