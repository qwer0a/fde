import time
import os
import json
import sys
from openai import OpenAI, OpenAIError
client = OpenAI(
    api_key = os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",timeout=15,max_retries=1)
消息 = [{"role":"system","content":"你是一个简洁的 Python 助教，回答不超过三句话"}]
总用时 = 0
总token = 0
轮数 = 0
if len(sys.argv) >1:
    if sys.argv[1] == "-p" and len(sys.argv)==3:
        消息.append({"role": "user", "content":sys.argv[2]})
        开始 = time.time()
        用量 = None
        全文 = ""
        try:
            response = client.chat.completions.create(model="deepseek-flash",
                                                            messages=消息,
                                                            stream=True,
                                                            stream_options={"include_usage": True},)
            for 块 in response:
                if 块.usage:
                    用量 = 块.usage
                if not 块.choices:
                    continue
                文本 = 块.choices[0].delta.content
                if 文本:
                    print(文本,end="",flush=True)
                    全文 += 文本
        except OpenAIError as e:
            print(f"\n调用失败：{e}")
            sys.exit(1)
        print()
        本轮用量 = 用量.total_tokens
        用时 = time.time() - 开始
        print(f"[本轮 {用时:.2f}s | in {用量.prompt_tokens} / out {用量.completion_tokens} | 合计 {用量.total_tokens}]")
else:
    while True:
        用户提示词 = input("您的agent已就绪,可随时向我提问,输入exit退出:  ")
        if  用户提示词 == "exit":
                print(f"共 {轮数} 轮，总 token {总token}，总用时 {总用时:.2f}")
                break
        else:
            用户消息 = {"role":"user","content":用户提示词}
            用量 = None
            全文 = ""
            消息.append(用户消息)
            开始 = time.time()
            try:
                    response = client.chat.completions.create(model="deepseek-flash",
                                                            messages=消息,
                                                            stream=True,
                                                            stream_options={"include_usage": True},)
                    for 块 in response:
                        if 块.usage:
                            用量 = 块.usage
                        if not 块.choices:
                            continue
                        文本 = 块.choices[0].delta.content
                        if 文本:
                            print(文本,end="",flush=True)
                            全文 += 文本
            except OpenAIError as e:
                    print(f"\n调用失败：{e}")
                    消息.pop()
                    continue
            print()
            本轮用量 = 用量.total_tokens
            用时 = time.time() - 开始
            print(f"[本轮 {用时:.2f}s | in {用量.prompt_tokens} / out {用量.completion_tokens} | 合计 {用量.total_tokens}]")
            消息.append({"role": "assistant", "content": 全文})
            总用时 += 用时
            总token += 本轮用量
            轮数 += 1