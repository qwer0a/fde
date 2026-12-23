import json
import os
from datetime import datetime

目录 = os.path.dirname(os.path.abspath(__file__))
日记文件 = os.path.join(目录, "情绪日记.json")
日志文件 = os.path.join(目录, "buddy.log")


def 写日志(内容: str) -> None:
    with open(日志文件, "a", encoding="utf-8") as f:
        f.write(内容 + "\n")


def 记情绪日记(用户: str, 情绪: str, 原因: str) -> str:
    表 = []
    if os.path.exists(日记文件):
        with open(日记文件, "r", encoding="utf-8") as f:
            表 = json.load(f)
    表.append({"时间": datetime.now().strftime("%Y-%m-%d %H:%M"), "用户": 用户, "情绪": 情绪, "原因": 原因})
    with open(日记文件, "w", encoding="utf-8") as f:
        json.dump(表, f, ensure_ascii=False, indent=2)
    return f"已记下：{情绪}（{原因}）"


def 执行工具(调用, 用户: str) -> str:
    try:
        函数 = 工具表[调用.function.name]
        参数 = json.loads(调用.function.arguments)
        return 函数(用户=用户, **参数)
    except Exception as e:
        return f"工具执行失败：{type(e).__name__}: {e}"


工具表 = {"log_mood": 记情绪日记}

tools = [{
    "type": "function",
    "function": {
        "name": "log_mood",
        "description": "把用户当下的情绪和原因记到情绪日记里。用户表达情绪（烦、气、累、开心）且原因明确，或用户明确说“帮我记一下”时调用。",
        "parameters": {
            "type": "object",
            "properties": {
                "情绪": {"type": "string", "description": "情绪词，如 烦躁 / 委屈 / 开心"},
                "原因": {"type": "string", "description": "为什么，一句话，如 排位连输三把"}
            },
            "required": ["情绪", "原因"]
        }
    }
}]