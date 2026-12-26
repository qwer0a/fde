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

## C 卷选拔：缺什么 → 插到哪（2026-12-26 插入，优先级高于原安排）

对照 C 卷（100 分 / 120 分钟；80 分在第 3–6 题，必须真跑 + 本人现场验收），当前缺 6 块，插入位置如下：

| C 卷考点 | 你现在缺什么 | 插到哪 | 落地练习 | 过关标准 |
|---|---|---|---|---|
| 纸面规则判断（Q1–Q2） | 规则看得懂，细节易漏：重复行只算一次、同表号不同记录不能合并、数值合格≠放行、原始台账只读、E_primary 口径 | 立即，W31 D2 | C 卷 Q1/Q2 限时 20 分钟 + 对照写错题 | 6 条唯一记录判断全对，每条带字段/原句依据 |
| 多工具 function calling（Q3） | 只看过单工具 `log_mood`，没亲手写过 | 提前到 W31 D3–D4（原阶段 3 前移） | 自写 `w30_practice/多工具agent.py`：≥2 个工具 + Pydantic 参数校验 + 完整 assistant(tool_calls)→tool→assistant 消息流 + 日志 | 手写能跑；能口述一轮消息流；参数非法时能报错重试 |
| 故障语义与幂等（Q4–Q5） | 没写过重试、回查、幂等业务键 | W31 D5（新增，原计划没有） | 假工具模拟 `WRITE_FAILED` / `UNKNOWN/RESPONSE_LOST` / `REJECTED`；`MAX_EXTRA_RETRIES = 1`；`idempotency_key = 批次号/记录号/review`；单条隔离 | 三种失败分支各有测试；重跑不重复；advance 后更新原事项不新建 |
| 证据链 & 日志（Q3–Q5） | 只有 `buddy.log` 简单日志，没有 source_ref、工具事件、状态快照 | W31 D6（并入阶段 5 可观测） | 适配器记录模型输出、工具名、参数、返回、状态快照到 jsonl；报告引用真实 task 编号 | 能靠日志复原一次运行；不手改 raw/state/tool_events |
| 权限边界（Q6） | 只有“提示词护栏”意识 | W31 D6（并入阶段 5 安全） | 白名单适配器只暴露 5 个业务工具；模型拿不到 init/advance/report/shell/文件写；权限在调用层，不在 prompt | 被问“哪一层限制、为什么一句不要越权不够”能答 1 分钟 |
| 现场改配置 + 复跑 + 讲解（Q6） | 没练过；代码若是 AI 写的容易讲不清 | W31 D7 + 阶段 7（求职前必练） | 把重试上限做成一个变量，现场 1→0；live_reject 目录复跑；对着日志讲“取了什么/工具返回什么/最终状态” | 10 分钟内完成改→跑→对照预判；能脱稿讲 3 分钟 |

**近期执行顺序（先完成 C 卷专项，再回原系统路线阶段 2）：**
- **W31 D1**：收尾阶段 1 补课——类型标注 + 类/self + Git 分支与 PR（拿 README 小改动走真实 PR）；订正上次模块/异常 5 题。
- **W31 D2**：C 卷 Q1–Q2 限时 20 分钟 + 批改。
- **W31 D3–D4**：多工具 function calling 自写实战。
- **W31 D5**：故障语义与幂等 + pytest。
- **W31 D6**：证据日志 + 权限白名单。
- **W31 D7**：限时模拟（有 lab：Q1–Q5 105 分钟全流程；无 lab：纸面 20 分钟 + mock 流水线 85 分钟）。
- **之后**：回到系统路线阶段 2（流式 + 异步）；原阶段 3 的多工具内容已提前练过，合并省略。

**待确认前置**：`agent_exam_lab.py` 还没拿到，Q3–Q6 无法真实演练；一拿到就先在 `normal` / `reject` / `timeout` 三个目录跑通并记录真实工具返回字段。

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

## 系统学习路线（2026-12-26 定稿，主线：Agent 应用开发）

先打一条竖线（一个能上公网的完整聊天 Agent），再补深度；一条主线 game-buddy，不开新项目。

| 阶段 | 学什么 | 落到项目上的产出 | 过关标准 |
|---|---|---|---|
| 1. Python 工程化（1 周） | 模块/类/异常/类型标注、pytest、Git 分支与 PR | 给 game-buddy 写 ≥10 条单测（mock 模型）+ GitHub Actions | 能讲清 pytest 怎么测“不调真模型” |
| 2. 模型层进阶（1 周） | 消息角色、temperature/top_p/max_tokens、SSE 流式、JSON Schema 结构化输出、超时重试分类 | `/chat` 改异步 + SSE；参数试验一页 | 能解释首字延迟、为什么流式、参数对输出的影响 |
| 3. 工具调用与单 Agent（2 周） | function calling 完整消息格式、多工具、Pydantic 参数校验、工具报错/超时/幂等、最大轮数防重复；手写循环 → LangGraph（StateGraph、checkpoint、HITL） | 加 1–2 个工具；LangGraph 版替代手写版，留 1 页对比 | 能画一轮 tool calling 消息流；能讲 LangGraph 和手写区别 |
| 4. 数据、记忆与 RAG（2 周） | SQLite/Postgres 建模与事务、索引；向量库（Chroma/pgvector）、切片、embedding、检索评估 | JSON→SQLite、token 持久化；守则/攻略知识库 + 10 题命中率 | 重启不掉登录；能说出召回率数字 |
| 5. 后端工程、安全与可观测（2 周） | async FastAPI、认证、限流（Redis/SQLite）、内容审核、注入攻防、工具权限；request_id 日志、Langfuse/LangSmith、成本预算 | 聊天网页（注册/登录/流式）；日志带 request_id；压测与成本曲线 | 10 并发不串用户；能答安全与成本面试题 |
| 6. 部署交付（1 周） | Docker Compose、Caddy/Nginx、域名 HTTPS、云服务器、备份、监控、CI/CD | Compose + 公网链接 + 部署/运维手册 + 3 分钟录屏 | 手机打开链接能注册聊天 |
| 7. 评测与求职（1 周，贯穿） | 基准集扩充、LLM-as-judge、回归进 CI、真人盲评、简历 STAR、面试 20 题 | 盲评收分、简历、面试答案 | 图 2 八步 + 补充 6 块都能口述 |

**先不学**：微调/训练、Transformer 数学、A2A 跨 Agent 协议、多智能体编排、K8s 深水区、低代码平台（了解即可）。
**FDE 方向暂缓**：验收单、客户沟通、投标交付等先放下；部署上线保留（属 Agent 开发工程能力）。

### 两张参考图的结论
- 图 1《AI Agent 全景架构》：方向对，偏企业平台蓝图，不可当学习路线。A2A Server 不是单 Agent 必经；多智能体不是初学者必学；RAG≠记忆；缺安全/观测/评测/部署。
- 图 2《Agent 智能体搭建（全流程）》：8 步顺序基本正确，可当 checklist。修正：顶部“LLM Google ADK”误标（ADK 是框架不是模型）；框架举例偏旧；记忆层把类型与存储介质混在一起；测试评估写得太薄。补充 6 块：安全与权限、可观测与成本、部署运维、状态与持久化、工具健壮性、RAG 细节与评估。

## 阶段 1 补课清单（用户提出，必须讲清）
- [x] 模块与 import：一个 .py 就是一个模块；`import X` vs `from X import Y`；导入时顶层代码会执行；`sys.path` 与找不到模块的原因；`if __name__ == "__main__"`；缓存 `sys.modules`
- [x] 异常：`try/except/raise`；异常层级；为什么不能宽泛 `except` 吞错（`APIStatusError` 吞掉 400 的真实坑）；`HTTPException` 如何变成 HTTP 响应；`except HTTPException: raise`
- [x] 类型标注：`参数: 类型`、`-> 返回类型`、`list[str]`、`X | None`；标注不强制校验，Pydantic 才校验；IDE 提示作用
- [x] 类与实例：`class`、`__init__`、`self`、实例属性 vs 类属性、方法调用；用项目里的 `BaseModel`（提问/账号体）和 `OpenAI` 客户端讲
- [x] Git 分支与 PR：`git switch -c` 开分支 → 改写 → commit → `git push -u origin 分支` → GitHub 开 PR → 合并（已用 `w30/stage1-补课记录` 走通 PR #1）

## 进度记录
- W30 D1：计划落盘；第 1 周 D1 闭卷测试（8 题：0 全对 / 5 半对 / 3 不会）
- W30 D2：重述《请求的一生》+ 第 5–8 题口述批改，核心意思基本到位
- W30 D3：系统路线并入计划；阶段 1 开始：安装 pytest、建 `game-buddy/tests/`
- W30 D4–D6：阶段 1 完成——手写 `tests/test_防线.py`（5 条）+ `tests/test_接口.py`（5 条，TestClient + monkeypatch），10 passed；GitHub Actions 首次运行成功（eaf1224）
- W30 D7：阶段 1 补课：模块/import、异常、类型标注、类与 self；区分 400（手写 HTTPException）与 422（FastAPI 自动校验失败）；Git 分支 `w30/stage1-补课记录` 上改本文件并开 PR 走一遍流程
- W30 D7：收到《现场型 Agent 工程师选拔 C 卷 v2》，完成可视化与可行性评估（当前准备度约 55%，带 AI 约 52–65 分）；C 卷 6 块缺口已插入 W31 专项（D1 补课收尾 → D2 纸面 → D3–D4 多工具 → D5 故障幂等 → D6 证据/权限 → D7 限时模拟）
- W30 D8：阶段 2 流式接入主项目——`buddy_agent.py` 加 `回答流式()`（AsyncOpenAI），`buddy_api.py` 加 `POST /chat/stream`（SSE）；本机 8005 实测逐块返回与 `{"结束": true}` 成功；新增 `tests/test_流式接口.py` 3 条（共 13 passed），README 补接口说明，提交 `2d90593` 已推送