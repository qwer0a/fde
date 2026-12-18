import os
import requests

key = os.environ["DEEPSEEK_API_KEY"]

resp = requests.post(
    "https://api.deepseek.com/chat/completions",
    headers={"Authorization": f"Bearer {key}"},
    json={
        "model": "deepseek-flash",
        "messages": [{"role": "user", "content": "用一句话解释什么是 API"}],
    },
    timeout=30,
)
print("状态码:", resp.status_code)
data = resp.json()
print(data["choices"][0]["message"]["content"])
print(data["usage"])




