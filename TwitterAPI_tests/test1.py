import os, requests

BEARER = os.getenv("TWITTER_BEARER_TOKEN")
url = "https://api.x.com/2/users/by/username/elonmusk"
headers = {"Authorization": f"Bearer {BEARER}"}

r = requests.get(url, headers=headers)
print("Status:", r.status_code)
print(r.text)
