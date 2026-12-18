import os
import requests
import json
key = os.environ["DEEPSEEK_API_KEY"]
消息 = [{"role":"system","content":"你是一个简洁的 Python 助教，回答不超过三句话"}]
while True:
    用户提示词 = input("您的agent已就绪,可随时向我提问,输入exit退出")
    if  用户提示词 == "exit":
        break
    else:
        用户消息 = {"role":"user","content":用户提示词}
        消息.append(用户消息)
        resp = requests.post("https://api.deepseek.com/chat/completions",
                             headers={"Authorization": f"Bearer {key}"},
                             json={"model": "deepseek-flash","messages": 消息,
                             "temperature":0,"stream": True}, 
                             stream=True, 
                             timeout=90)
        全文 = ""
        for 行 in resp.iter_lines():
            if not 行:
                continue
            字节行转字符串 = 行.decode("utf-8")
            if 字节行转字符串 == "data: [DONE]":
                print(" ")
                break
            if not 字节行转字符串.startswith("data: "):
                continue
            块 = json.loads(字节行转字符串.removeprefix("data: "))
            内容 = 块["choices"][0]["delta"].get("content")
            if 内容:
                print(内容,end="",flush=True)
                全文 += 内容
        print()
        消息.append({"role": "assistant", "content": 全文})
 #      print(行["usage"])
 #       print(行["choices"][0]["finish_reason"])