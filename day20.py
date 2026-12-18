import os
import requests

key = os.environ["DEEPSEEK_API_KEY"]

resp = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers={"Authorization": f"Bearer {key}"},
    json={
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": "我是零基础，学 Python 该先学什么"}],
    },
    timeout=30,
)
data = resp.json()
print(data["choices"][0]["message"]["content"])
print(data["usage"])




