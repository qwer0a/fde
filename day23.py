from openai import OpenAI
import os
import json
client = OpenAI(
    api_key = os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
消息 = [{"role":"system","content":"你是一个简洁的 Python 助教，回答不超过三句话"}]
while True:
    用户提示词 = input("您的agent已就绪,可随时向我提问,输入exit退出")
    if  用户提示词 == "exit":
        break
    else:
        用户消息 = {"role":"user","content":用户提示词}
        消息.append(用户消息)
        response = client.chat.completions.create(model="deepseek-flash",
                                                  messages=消息,
                                                  stream=True,
                                                  extra_body={"thinking": {"type": "enabled"}},
                                                  reasoning_effort="low",
                                                  stream_options={"include_usage": True})
        总token = 0
        总用时 = 0
        用量 = None
        全文 = ""
        for 块 in response:
            if 块.usage:
                用量 = 块.usage
            if not 块.choices:
                continue
            文本 = 块.choices[0].delta.content
            if 文本:
                print(文本,end="",flush=True)
                全文 += 文本
        print()
        消息.append({"role": "assistant", "content": 全文})
        print(用量)