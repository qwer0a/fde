# W30 起：Agent 开发补短板计划

目标岗位：Agent 应用开发（初级/转行）。总原则：**不堆新项目**，把「陪玩搭子」做深做透，从本地原型变成面试官能打开链接用的产品，同时把已有代码变成自己能讲、能写、能改的东西。

## 能力差距一览（按优先级）

| 优先级 | 短板 | 现状 | 补完的标准 |
|---|---|---|---|
| P0 | 项目「属于自己」 | 助手写的，自己照做 | 闭卷画架构、口述 8 道防线、能手写最小 Agent |
| P0 | 流式 + 异步 | 同步调用，一次性返回 | `/chat` 改 async + SSE，首字立刻出现 |
| P0 | 数据库持久化 | users.json / memory.json，token 在内存 | SQLite 存用户/消息/记忆/日志，重启不掉登录 |
| P0 | Agent 框架 | 只有手写循环 | LangGraph 重写一版，能讲 state/checkpoint 和手写区别 |
| P0 | 公网部署 | 只本机 127.0.0.1:8001 | Docker Compose + 云服务器 + 域名 HTTPS，手机能开 |
| P0 | 测试与 CI | 只有评测脚本 | pytest ≥10 条 + GitHub Actions 推送自动跑 |
| P1 | RAG 项目化 | W16 脚本，没进项目 | 知识库 + 向量库 + 10 题检索命中率 |
| P1 | 多工具 + 结构化输出 | 单工具 log_mood | 再加 1~2 个工具，Pydantic 校验参数，失败重试 |
| P1 | 可观测升级 | 日志 + /stats | request_id 贯穿日志、token/费用/耗时、了解 tracing 工具 |
| P1 | 能改的聊天网页 | 只有 voice.html | 注册/登录/对话/流式渲染，手机能用 |
| P2 | MCP | 没接触 | 把工具包成 MCP server 或接一个 MCP |
| P2 | 多 Agent / Redis / K8s 基础 | 没接触 | 了解即可，不深挖 |

**不花时间**：模型微调/训练、Transformer 数学、低代码平台主打、继续加新功能、追评测满分。

## 四周安排（每天约 90 分钟，做不完顺延不跳过）

### 第 1 周：讲得清 + 测得住
- D1 闭卷测试：架构与 8 道防线、评测判据（助手出题、批改）
- D2 补漏：按错题回看对应代码，用自己的话写一页「请求的一生」
- D3–D4 从空文件手写最小 Agent：FastAPI + DeepSeek + 一个工具 + 循环（不抄原代码）
- D5 给 game-buddy 补 pytest ≥10 条（mock 模型调用）+ GitHub Actions
- 验收：随便指一个文件，能讲清数据怎么流、哪里会错、怎么测

### 第 2 周：流式 + 异步 + 数据库
- 读 `buddy_api.py` / `buddy_agent.py`，搞懂同步阻塞在哪
- `/chat` 改 `AsyncClient` + `StreamingResponse`（SSE）；聊天网页接流式
- JSON → SQLite：用户表、消息表、记忆表、日志表；token 持久化（JWT 或落库）
- 验收：重启服务不掉登录；首字立刻出来；10 个并发不串用户

### 第 3 周：框架 + 多工具 + RAG
- LangGraph 重写 `buddy_agent`（读记忆→模型→工具→写记忆），保留手写版对比，写一页选型对比
- 多工具 + Pydantic 参数校验 + 失败重试 + 最大轮数/重复调用检测
- 把情绪守则/危机资源/攻略做成知识库 + Chroma 或 pgvector，配 10 题检索命中率
- 验收：能讲 ReAct 循环、state/checkpoint、检索命中率数字

### 第 4 周：上公网 + 包装
- Docker Compose（api + Caddy/Nginx）+ 轻量云服务器 + 域名 HTTPS + 数据卷
- `.env` 管密钥、每日备份脚本、request_id 日志、成本上限
- 3 分钟演示录屏；简历 3 条 STAR（带数字）；面试 Q&A 20 题
- 验收：手机打开链接能注册聊天

## 面试自检 10 题
1. 为什么用 SSE 不用 WebSocket？FastAPI 里怎么实现？
2. asyncio 服务里调同步 requests 会发生什么？
3. tool calling 一轮完整消息长什么样（assistant tool_calls → tool → assistant）？
4. 怎么防模型反复调同一个工具？最大轮数、重复检测、超时放哪？
5. 为什么记忆要摘要而不是全塞？窗口和成本怎么算？
6. LangGraph 的 state / checkpoint 是什么？和手写循环比优势在哪？
7. RAG 的检索效果怎么评？
8. Prompt 注入怎么防？为什么关键词表不够？
9. 100 个并发打 /chat 瓶颈在哪？限流是单机的怎么办？
10. 单次对话成本多少？怎么设预算上限并降级？

## 进度记录
- W30 D1：计划落盘；第 1 周 D1 闭卷测试开始