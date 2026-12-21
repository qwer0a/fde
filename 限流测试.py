import requests
for i in range(6):
    r = requests.post("http://127.0.0.1:8000/chat", json={"问题": "你好"})
    print(i + 1, r.status_code, r.json())
