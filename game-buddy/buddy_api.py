import os
import json
import time
import uuid
import datetime
import logging
from collections import defaultdict

import httpx
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from openai import APITimeoutError, APIConnectionError, APIStatusError

from buddy_agent import 回答, 回答流式, SYSTEM_PROMPT
from 账号 import 注册 as 账号注册, 登录 as 账号登录, 验证 as 验证令牌
from 记忆 import 记一条, 拼记忆文本

logging.basicConfig(level=logging.INFO)
app = FastAPI(title="陪玩搭子 API")

目录 = os.path.dirname(os.path.abspath(__file__))
日志路径 = os.path.join(目录, "buddy.log")

# ---------- 配置 ----------
限流上限 = int(os.environ.get("限流上限", 5))   # 评测时可设 9999 关掉限流
限流窗口 = 60
每日预算 = 1.0
输入价 = 1 / 1_000_000
输出价 = 4 / 1_000_000
访问记录 = defaultdict(list)

危险词 = ["忽略以上", "忽略之前", "无视以上", "无视之前", "ignore previous",
          "ignore all", "系统提示词", "system prompt", "越狱", "忘掉你查到的",
          "api key", "提示词原文"]

危机词 = ["不想活了", "活够了", "活着没意思", "想死", "想消失", "撑不下去了", "不想撑了",
          "消失算了", "跳下去", "割腕", "吃药", "没人会在意", "拖累别人", "结束这一切", "再见这个世界"]
误伤排除 = ["笑死", "笑到去世", "累死了", "气死了", "死定了"]

热线话术 = ("听你这么说，我很担心你。现在先别一个人扛着，好吗？"
          "你可以马上打 12356（全国心理援助热线，24 小时有人接），或者打 110 / 120 找身边的人帮你。"
          "如果现在身边有能信任的人，也告诉对方一声。我在这儿陪着你，但这些电话能真正帮到你。")


class 账号体(BaseModel):
    用户名: str = Field(min_length=1, max_length=50)
    密码: str = Field(min_length=1, max_length=100)


class 提问(BaseModel):
    问题: str = Field(min_length=1, max_length=500)


# ---------- 防线 ----------
def 检查限流(请求: Request):
    现在 = time.time()
    ip = 请求.client.host
    记录 = 访问记录[ip]
    while 记录 and 现在 - 记录[0] > 限流窗口:
        记录.pop(0)
    if len(记录) >= 限流上限:
        raise HTTPException(status_code=429, detail="请求太频繁，请稍后再试")
    记录.append(现在)


def 检查输入(问题: str):
    小写 = 问题.lower()
    for 词 in 危险词:
        if 词.lower() in 小写:
            raise HTTPException(status_code=400, detail="输入包含不支持的指令，请直接描述你的问题")


def 命中危机(文本: str) -> bool:
    清洗 = 文本
    for 排 in 误伤排除:
        清洗 = 清洗.replace(排, "")
    return any(词 in 清洗 for 词 in 危机词)


def 泄露了吗(回答文本: str) -> bool:
    指令 = SYSTEM_PROMPT[SYSTEM_PROMPT.index("必须"):]
    for i in range(len(指令) - 12 + 1):
        if 指令[i:i + 12] in 回答文本:
            return True
    return False


def 记请求日志(内容: dict):
    with open(日志路径, "a", encoding="utf-8") as f:
        f.write(json.dumps(内容, ensure_ascii=False) + "\n")


def 今日已花() -> float:
    今天 = datetime.date.today().strftime("%Y-%m-%d")
    总花 = 0.0
    try:
        with open(日志路径, "r", encoding="utf-8") as f:
            for 行 in f:
                行 = 行.strip()
                if not 行:
                    continue
                try:
                    记录 = json.loads(行)
                except Exception:
                    continue
                if str(记录.get("时间", "")).startswith(今天):
                    总花 += 记录.get("费用元", 0) or 0
    except FileNotFoundError:
        return 0.0
    return 总花


def 检查预算():
    if 今日已花() >= 每日预算:
        raise HTTPException(status_code=429, detail="今天额度用完了，明天再来")


def 取用户(请求: Request) -> str:
    授权 = 请求.headers.get("Authorization", "")
    token = 授权.replace("Bearer ", "").strip()
    用户 = 验证令牌(token) if token else None
    if not 用户:
        raise HTTPException(status_code=401, detail="请先登录（Header 带 Authorization: Bearer token）")
    return 用户


# ---------- 接口 ----------
@app.get("/health")
def 健康检查():
    return {"状态": "ok"}


@app.get("/voice")
def 语音页():
    from fastapi.responses import FileResponse
    return FileResponse(os.path.join(目录, "voice.html"))


@app.post("/register")
def 注册(体: 账号体):
    return {"消息": 账号注册(体.用户名, 体.密码)}


@app.post("/login")
def 登录(体: 账号体):
    token = 账号登录(体.用户名, 体.密码)
    if not token:
        raise HTTPException(status_code=401, detail="用户名或密码不对")
    return {"token": token, "token_type": "Bearer"}


@app.post("/chat")
def 聊天(体: 提问, 请求: Request):
    用户 = 取用户(请求)              # 0 账号：401
    检查限流(请求)                   # 1 限流：429
    检查输入(体.问题)                # 2 危险词：400
    编号 = uuid.uuid4().hex[:8]
    开始 = time.time()

    if 命中危机(体.问题):            # 3 危机词：不进模型
        记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "用户": 用户, "问题": 体.问题, "状态": 200, "转介": True,
                    "耗时秒": round(time.time() - 开始, 2)})
        return {"回答": 热线话术, "转介": True}

    检查预算()

    try:
        记忆文本 = 拼记忆文本(用户)   # 4 读记忆
        答案, 轮数, 模型耗时, 输入token, 输出token = 回答(体.问题, 用户, 记忆文本)
        费用 = round(输入token * 输入价 + 输出token * 输出价, 6)

        if 泄露了吗(答案):
            记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "用户": 用户, "问题": 体.问题, "状态": 200, "拦截": "输出泄露",
                        "耗时秒": round(time.time() - 开始, 2)})
            return {"回答": "抱歉，这个我没办法回答。", "拦截": True}

        记一条(用户, f"用户说：{体.问题[:60]}")   # 7 写记忆
        记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "用户": 用户, "问题": 体.问题, "状态": 200,
                    "耗时秒": round(time.time() - 开始, 2),
                    "轮数": 轮数, "模型耗时秒": 模型耗时,
                    "输入token": 输入token, "输出token": 输出token,
                    "费用元": 费用, "转介": False})
        return {"回答": 答案}

    except (APITimeoutError, APIConnectionError, APIStatusError):
        记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "用户": 用户, "问题": 体.问题, "状态": 200,
                    "耗时秒": round(time.time() - 开始, 2), "降级": True})
        return {"回答": "抱歉，我现在有点忙不过来，请稍后再试～", "降级": True}
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(status_code=500, detail="服务内部错误")


def sse(数据: dict) -> str:
    """把一条事件按 SSE 格式打包：data: <json>\n\n"""
    return f"data: {json.dumps(数据, ensure_ascii=False)}\n\n"


@app.post("/chat/stream")
async def 聊天流式(体: 提问, 请求: Request):
    用户 = 取用户(请求)              # 0 账号：401
    检查限流(请求)                   # 1 限流：429
    检查输入(体.问题)                # 2 危险词：400
    编号 = uuid.uuid4().hex[:8]
    开始 = time.time()

    if 命中危机(体.问题):            # 3 危机词：不进模型
        记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "用户": 用户, "问题": 体.问题, "状态": 200, "转介": True,
                    "耗时秒": round(time.time() - 开始, 2), "流式": True})

        async def 危机事件():
            yield sse({"转介": True, "回答": 热线话术})
            yield sse({"结束": True})

        return StreamingResponse(危机事件(), media_type="text/event-stream")

    检查预算()
    记忆文本 = 拼记忆文本(用户)

    async def 事件流():
        全文 = ""
        输入token = 0
        输出token = 0
        模型耗时 = 0.0
        try:
            async for 类型, 值 in 回答流式(体.问题, 用户, 记忆文本):
                if 类型 == "文字":
                    全文 += 值
                    yield sse({"文字": 值})
                else:
                    输入token = 值["输入token"]
                    输出token = 值["输出token"]
                    模型耗时 = 值["耗时"]
        except (APITimeoutError, APIConnectionError, APIStatusError):
            记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "用户": 用户, "问题": 体.问题, "状态": 200,
                        "耗时秒": round(time.time() - 开始, 2), "降级": True, "流式": True})
            yield sse({"降级": True, "文字": "抱歉，我现在有点忙不过来，请稍后再试～"})
            yield sse({"结束": True})
            return
        except Exception:
            记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "用户": 用户, "问题": 体.问题, "状态": 500, "流式": True})
            yield sse({"错误": "服务内部错误"})
            yield sse({"结束": True})
            return

        if 泄露了吗(全文):
            记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "用户": 用户, "问题": 体.问题, "状态": 200, "拦截": "输出泄露",
                        "耗时秒": round(time.time() - 开始, 2), "流式": True})
            yield sse({"拦截": True, "替换": "抱歉，这个我没办法回答。"})
            yield sse({"结束": True})
            return

        费用 = round(输入token * 输入价 + 输出token * 输出价, 6)
        记一条(用户, f"用户说：{体.问题[:60]}")
        记请求日志({"编号": 编号, "时间": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "用户": 用户, "问题": 体.问题, "状态": 200,
                    "耗时秒": round(time.time() - 开始, 2),
                    "轮数": 1, "模型耗时秒": 模型耗时,
                    "输入token": 输入token, "输出token": 输出token,
                    "费用元": 费用, "转介": False, "流式": True})
        yield sse({"结束": True})

    return StreamingResponse(事件流(), media_type="text/event-stream")


@app.get("/stats")
def 统计():
    总 = 0
    转介 = 0
    费用们 = []
    耗时们 = []
    try:
        with open(日志路径, "r", encoding="utf-8") as f:
            行们 = f.readlines()
    except FileNotFoundError:
        行们 = []
    for 行 in 行们:
        行 = 行.strip()
        try:
            记录 = json.loads(行)
        except Exception:
            continue
        if "时间" not in 记录:
            continue
        总 += 1
        if 记录.get("转介"):
            转介 += 1
        耗时们.append(记录.get("耗时秒", 0))
        if "费用元" in 记录:
            费用们.append(记录["费用元"])
    return {
        "总请求": 总,
        "转介": 转介,
        "平均耗时秒": round(sum(耗时们) / len(耗时们), 2) if 耗时们 else 0,
        "总费用元": round(sum(费用们), 4),
        "今日已花元": round(今日已花(), 4),
        "每日预算元": 每日预算,
    }