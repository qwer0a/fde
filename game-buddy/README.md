# 陪玩搭子（game-buddy）

陪打游戏的人吐槽的 AI 搭子：会接情绪、有长记忆、有账号、能语音聊。案例文档见上级目录 `W26-case-study初稿.md`。

## 运行

```powershell
cd C:\Users\河豚\Desktop\fde\game-buddy
$env:DEEPSEEK_API_KEY = "你的 key"
python -m uvicorn buddy_api:app --host 127.0.0.1 --port 8001
```

- 接口文档：http://127.0.0.1:8001/docs
- 语音页（用 Edge 打开）：http://127.0.0.1:8001/voice
- 评测时关掉限流：`$env:限流上限="9999"` 再启动（默认 5 次/分钟）

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | /health | 健康检查 |
| POST | /register | {用户名, 密码} 注册（sha256 加盐存 users.json） |
| POST | /login | 返回 {token}，之后 Header 带 `Authorization: Bearer <token>` |
| POST | /chat | {问题}，需 token；返回 {回答}，命中危机词时 `转介: true` |
| GET | /stats | 总请求/转介数/平均耗时/费用 |
| GET | /voice | 语音页 |

## 文件

| 文件 | 作用 |
|---|---|
| 账号.py | 注册/登录/令牌校验 |
| 记忆.py | memory.json 读写（最近 20 条 + 摘要） |
| buddy_tools.py | 工具 log_mood（记情绪日记 → 情绪日记.json） |
| buddy_agent.py | SYSTEM_PROMPT + Agent 循环 |
| buddy_api.py | FastAPI 入口 + 全部防线（token/限流/危险词/危机词/泄露/预算） |
| voice.html | 语音前端（Web Speech API） |
| 情绪回应守则.md / 危机资源.md | 规则与热线（提示词/话术来源） |
| eval_buddy.py | 主评测 50 条（20 共情 / 15 危机 / 5 误伤 / 10 工具） |
| eval_round2.py | 难例 10 条 |
| eval_round3.py | 新语料复测 30 条 |
| 游戏.py | 猜数字状态机（暂缓留档，未接入） |

运行产生的 `users.json`、`memory.json`、`情绪日记.json`、`buddy.log` 不进 git。

## 评测

```powershell
# 先以 限流上限=9999 启动服务，然后：
python eval_buddy.py     # → 评测基线.json
python eval_round2.py    # → 难例10_首跑.json
python eval_round3.py    # → 新语料复测.json
```

最近结果：主评测 20/20、15/15、5/5、10/10；难例自动 10/10；新语料 30/30。

## Docker（可选）

```powershell
docker build -t buddy-api:v1 .
docker run -d --name buddy -p 8002:8000 -e DEEPSEEK_API_KEY=$env:DEEPSEEK_API_KEY -e TZ=Asia/Shanghai buddy-api:v1
```

容器内没有挂卷，重启容器后账号/记忆会丢（数据文件在容器里）。要保留就把 `users.json`、`memory.json`、`情绪日记.json`、`buddy.log` 所在目录挂进去。