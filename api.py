import os
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from openai import OpenAI, APITimeoutError, APIConnectionError, APIStatusError
from agent_d1 import 全部块, SYSTEM_PROMPT, 写日志
from tool_chat import tools, 执行工具
from pydantic import BaseModel, Field
app = FastAPI(title="咖啡店助手 API")
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)
class 提问(BaseModel):
    问题: str = Field(min_length=1, max_length=500)
@app.get("/health")
def 健康检查():
    return {"状态": "ok"}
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
    while True:
        轮数 += 1
        print(f"--- 第 {轮数} 轮 ---")
        if 轮数 > 5:
            print("超过最大轮数，强制停止")
            break
        response = client.chat.completions.create(
                        model="deepseek-flash",
                        messages=messages,
                        stream=False,
                        tools=tools,
                    )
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
            return 回复.content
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
    return "抱歉，这个问题我暂时答不上来。"
@app.post("/chat")
def 聊天(体: 提问):
    try:
        return {"回答": 回答(体.问题)}
    except APITimeoutError:
        raise HTTPException(status_code=504, detail="模型响应超时，请稍后再试")
    except APIConnectionError:
        raise HTTPException(status_code=502, detail="连不上模型服务，请稍后再试")
    except APIStatusError:
        raise HTTPException(status_code=502, detail="模型服务返回异常")
    except Exception:
        raise HTTPException(status_code=500, detail="服务内部错误")

