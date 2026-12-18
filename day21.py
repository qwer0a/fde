import os
import requests

key = os.environ["DEEPSEEK_API_KEY"]
消息 = [{"role":"system","content":"你是一个简洁的 Python 助教，回答不超过三句话"}]
while True:
    用户提示词 = input("您的agent已就绪,可随时向我提问,输入exit退出")
    if  用户提示词 == "exit":
        break
    else:
        用户消息 = {"role":"user","content":用户提示词}
        消息.append(用户消息)
        resp = requests.post(
            "https://api.deepseek.com/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={"model": "deepseek-flash","messages": 消息,"max_tokens":20,"temperature":0},timeout=30,)
        data = resp.json()
        print(data["choices"][0]["message"]["content"])
        回答信息 = {"role":data["choices"][0]["message"]["role"],"content":data["choices"][0]["message"]["content"]}
        消息.append(回答信息)
        print(data["usage"])
        print(data["choices"][0]["finish_reason"])