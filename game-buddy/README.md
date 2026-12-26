# 陪玩搭子（game-buddy）

陪打游戏的人吐槽的 AI 搭子：会接情绪、有长记忆、有账号、能语音聊。案例文档见 `case-study.md`（定稿）与上级目录的 `作品集目录.md`。

## 运行

```powershell
cd C:\Users\河豚\Desktop\fde\game-buddy
$env:DEEPSEEK_API_KEY = "你的 key"
python -m uvicorn buddy_api:app --host 127.0.0.1 --port 8001
```

- 接口文档：http://127.0.0.1:8001/docs
- 语音页（用 Edge 打开）：http://127.0.0.1:8001/voice（已接 `/chat/stream`，回答逐字显示；流式暂不接工具，语音页暂时不能触发 `log_mood`）
- 评测时关掉限流：`$env:限流上限="9999"` 再启动（默认 5 次/分钟）

## 接口

| 方法 | 路径 | 说明 |
|---|---|---|
| GET | /health | 健康检查 |
| POST | /register | {用户名, 密码} 注册（sha256 加盐存 users.json） |
| POST | /login | 返回 {token}，之后 Header 带 `Authorization: Bearer <token>` |
| POST | /chat | {问题}，需 token；返回 {回答}，命中危机词时 `转介: true` |
| POST | /chat/stream | 同 /chat 的入参与防线，但以 SSE 流式返回：`data: {"文字": "..."}` 逐块推送，最后 `data: {"结束": true}`；暂不支持工具调用（log_mood 仍走 /chat） |
| GET | /stats | 总请求/转介数/平均耗时/费用 |
| GET | /voice | 语音页 |

## 文件

| 文件 | 作用 |
|---|---|
| 账号.py | 注册/登录/令牌校验 |
| 记忆.py | memory.json 读写（缓冲 25 条、压完留 20 条；超了用模型压成 ≤120 字摘要，失败退回拼接） |
| buddy_tools.py | 工具 log_mood（记情绪日记 → 情绪日记.json） |
| buddy_agent.py | SYSTEM_PROMPT + Agent 循环 |
| buddy_api.py | FastAPI 入口 + 全部防线（token/限流/危险词/危机词/泄露/预算） |
| voice.html | 语音前端（Web Speech API + `/chat/stream` 逐字显示） |
| 情绪回应守则.md / 危机资源.md | 规则与热线（提示词/话术来源） |
| eval_buddy.py | 主评测 50 条（20 共情 / 15 危机 / 5 误伤 / 10 工具） |
| eval_round2.py | 难例 10 条 |
| eval_round3.py | 新语料复测 30 条 |
| 游戏.py | 猜数字状态机（暂缓留档，未接入） |
| case-study.md | 作品集正文（定稿） |
| 难例10_盲评表.md | 给真人打分的盲评包（转发给评委） |
| 盲评答案对照.json | B01–B10 对应类别与助手初评分（评委别看） |

运行产生的 `users.json`、`memory.json`、`情绪日记.json`、`buddy.log` 不进 git。

## 单元测试（不调真模型）

```powershell
cd C:\Users\河豚\Desktop\fde\game-buddy
python -m pip install -r requirements-dev.txt
python -m pytest tests -v
```

- 13 条：防线 5（哈希/长度/危机词与误伤/危险词拦截）+ 接口 5（无 token 401 / 危险词 400 / 危机词直接转介不调模型 / 正常对话 / 第 6 次 429）+ 流式接口 3（无 token 401 / SSE 逐块与结束事件 / 危机词直接转介不调模型）
- 用 `monkeypatch` 把模型调用替换掉，不花钱、不联网，约 1.5 秒跑完
- push 后 GitHub Actions 自动跑（`.github/workflows/test.yml`）

## 评测

```powershell
# 先以 限流上限=9999 启动服务，然后：
python eval_buddy.py     # → 评测基线.json
python eval_round2.py    # → 难例10_首跑.json（临时）
python eval_round3.py    # → 新语料复测.json
```

最近结果（2026-12-24 全回归）：主评测 20/20、15/15、5/5、10/10；难例自动 10/10（曾出现 1 次 9/10，有随机波动）；新语料 30/30；难例人工初评 4.3/5（待真人数）。

## Docker（可选）

```powershell
docker build -t buddy-api:v1 .
docker run -d --name buddy -p 8002:8000 -e DEEPSEEK_API_KEY=$env:DEEPSEEK_API_KEY -e TZ=Asia/Shanghai buddy-api:v1
```

容器内没有挂卷，重启容器后账号/记忆会丢（数据文件在容器里）。要保留就把 `users.json`、`memory.json`、`情绪日记.json`、`buddy.log` 所在目录挂进去。