import os
import httpx
import json
import datetime
import time
import logging
import uuid
from fastapi import FastAPI, HTTPException, Request, Response
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from openai import OpenAI, APITimeoutError, APIConnectionError, APIStatusError
from agent_d1 import 全部块, SYSTEM_PROMPT, 写日志
from tool_chat import tools, 执行工具
from pydantic import BaseModel, Field
from collections import defaultdict
from fastapi import FastAPI, HTTPException, Request
logging.basicConfig(level=logging.INFO)
app = FastAPI(title="咖啡店助手 API")
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=8, max_retries=1)
class 提问(BaseModel):
    问题: str = Field(min_length=1, max_length=500)
访问记录 = defaultdict(list)
答案缓存 = {}   # 问题 -> 成功过的答案（只在内存里，重启清空）
故障模拟 = False      # 测试开关：打开后假装模型连不上，走了 except 分支
限流上限 = 5
限流窗口 = 60
def 记请求日志(内容: dict):
    with open("api.log", "a", encoding="utf-8") as f:
        f.write(json.dumps(内容, ensure_ascii=False) + "\n")
def 检查限流(请求: Request):
    现在 = time.time()
    ip = 请求.client.host
    记录 = 访问记录[ip]
    while 记录 and 现在 - 记录[0] > 限流窗口:   # 把窗口中过期的划掉
        记录.pop(0)
    if len(记录) >= 限流上限:
        raise HTTPException(status_code=429, detail="请求太频繁，请稍后再试")
    记录.append(现在)
@app.get("/health")
def 健康检查():
    return {"状态": "ok"}
@app.get("/debug/故障")
def 切换故障开关():
    global 故障模拟
    故障模拟 = not 故障模拟
    return {"故障模拟": 故障模拟}
@app.get("/hello")
def 打招呼(name: str = "世界"):
    return {"消息": f"你好，{name}！"}
def 回答(问题: str)-> str:
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.append({"role": "user", "content": 问题})
    轮数 = 0
    已用token = 0
    已调用 = set()
    之前长度 = len(messages)
    模型耗时 = 0.0
    while True:
        轮数 += 1
        print(f"--- 第 {轮数} 轮 ---")
        if 轮数 > 5:
            print("超过最大轮数，强制停止")
            break
        开始 = time.time()
        response = client.chat.completions.create(
                        model="deepseek-flash",
                        messages=messages,
                        stream=False,
                        tools=tools,
                    )
        本轮耗时 = round(time.time() - 开始, 2)
        模型耗时 += 本轮耗时
        print(f"  本轮模型耗时 {本轮耗时}s")
        回复 = response.choices[0].message
        已用token += response.usage.total_tokens
        print("本轮累计 token:", 已用token)
        if 已用token > 8000:
            print(f"⚠️ token 超预算（{已用token}），强制停止")
            del messages[之前长度:]
            break
        之前长度 = len(messages)
        messages.append(回复)
        if not 回复.tool_calls:
            print(回复.content)
            return 回复.content, 轮数, round(模型耗时, 2)
        for 调用 in 回复.tool_calls:
            print(f"  → 模型要求调用：{调用.function.name}({调用.function.arguments})")
            键 = (调用.function.name, 调用.function.arguments)
            if 键 in 已调用:
                print("  ⚠️ 重复调用：", 键)
                结果 = 执行工具(调用) + "\n（注意：这个一模一样的调用刚才已经过一次了，结果不变，不要重复。）"
            else:
                已调用.add(键)
                结果 = 执行工具(调用)
            messages.append({"role":"tool", "tool_call_id":调用.id, "content":结果})
            写日志(f"轮{轮数} | {调用.function.name} | {调用.function.arguments[:60]} | {结果[:30]}")
    return "抱歉，这个问题我暂时答不上来。", 轮数, round(模型耗时, 2)
@app.get("/stats")
def 统计():
    总 = 0
    成功 = 0
    降级 = 0
    缓存 = 0
    兜底 = 0
    耗时们 = []
    轮数们 = []
    模型耗时们 = []
    with open("api.log", "r", encoding="utf-8") as f:
        for 行 in f:
            行 = 行.strip()
            if not 行:
                continue
            try:
                记录 = json.loads(行)
            except Exception:
                continue
            总 += 1
            if 记录.get("降级"):
                降级 += 1
                if 记录.get("来源") == "缓存":
                    缓存 += 1
                elif 记录.get("来源") == "兜底":
                    兜底 += 1
            else:
                成功 += 1
            耗时们.append(记录.get("耗时秒", 0))
            轮数们.append(记录.get("轮数", 0))
            模型耗时们.append(记录.get("模型耗时秒", 0))
    return {
        "总请求": 总,
        "成功": 成功,
        "降级": 降级,
        "缓存": 缓存,
        "兜底": 兜底,
        "平均耗时秒": round(sum(耗时们) / len(耗时们), 2) if 耗时们 else 0,
        "最慢耗时秒": max(耗时们) if 耗时们 else 0,
        "平均轮数": round(sum(轮数们) / len(轮数们), 2) if 轮数们 else 0,
        "平均模型耗时秒": round(sum(模型耗时们) / len(模型耗时们), 2) if 模型耗时们 else 0,

    }
@app.post("/chat")
def 聊天(体: 提问, 请求: Request, 响应: Response):
    检查限流(请求)
    编号 = uuid.uuid4().hex[:8]
    响应.headers["X-Request-ID"] = 编号
    开始 = time.time()
    try:
        if 故障模拟:
            raise APIConnectionError(request=httpx.Request("POST", "http://debug"))
        答案, 轮数, 模型耗时 = 回答(体.问题)
        答案缓存[体.问题] = 答案
        记请求日志({"编号": 编号,"时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "问题": 体.问题, "状态": 200,
                    "耗时秒": round(time.time() - 开始, 2),
                    "轮数": 轮数, "模型耗时秒": 模型耗时,
                    "降级": False})
        return {"回答": 答案}
    except (APITimeoutError, APIConnectionError, APIStatusError):
        if 体.问题 in 答案缓存:
            记请求日志({"时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "问题": 体.问题, "状态": 200,
                        "耗时秒": round(time.time() - 开始, 2),
                        "降级": True, "来源": "缓存"})  
            return {"回答": 答案缓存[体.问题], "来源": "缓存"}
        记请求日志({"时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "问题": 体.问题, "状态": 200,
                    "耗时秒": round(time.time() - 开始, 2),
                    "降级": True, "来源": "兜底"})        
        return {"回答": "抱歉，我现在有点忙不过来，请稍后再试～", "降级": True}

    except Exception:
        raise HTTPException(status_code=500, detail="服务内部错误")

