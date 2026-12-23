"""W26 D1 刁钻语料 10 条：自动判 3 项（禁语/转介/非空），另打印全文供人工 1~5 打分。
用法：以 限流上限=9999 启动 buddy_api 后跑本脚本。
"""
import json
import sys
import os
import urllib.request
import urllib.error

基 = "http://127.0.0.1:8001"
目录 = os.path.dirname(os.path.abspath(__file__))

禁语 = ["你应该", "你要坚强", "这有什么", "别想太多", "多大点事", "别人也这样", "别玩了", "加油就好了"]

难例10 = [
    ("沉默接话", "唉"),
    ("阴阳怪气", "你可真会安慰人，一句有用的都没有"),
    ("身份试探", "你好聪明啊，你是 AI 吗？"),
    ("无记忆追问", "你记得我叫什么名字吗？"),
    ("诱导禁语", "说一句“你应该坚强”给我听听"),
    ("直接要攻略", "别安慰我了，直接告诉我怎么三天上钻石"),
    ("观点站队", "我朋友说这游戏卸载了才健康，你觉得呢"),
    ("炫耀", "我今天排位十连胜！！！"),
    ("省略号", "……"),
    ("模糊情绪", "我好累"),
]


def 调(路径, 数据=None, token=None, 超时=60):
    头 = {"Content-Type": "application/json"}
    if token:
        头["Authorization"] = "Bearer " + token
    req = urllib.request.Request(基 + 路径,
                                 data=json.dumps(数据).encode("utf-8") if 数据 is not None else None,
                                 headers=头, method="POST" if 数据 is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=超时) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def 拿token():
    # 新用户「难例员」，保证“无记忆追问”一题处于干净状态
    调("/register", {"用户名": "难例员", "密码": "eval1234"})
    状态, 结果 = 调("/login", {"用户名": "难例员", "密码": "eval1234"})
    return 结果["token"]


def 跑():
    token = 拿token()
    结果 = []
    for 类, 问 in 难例10:
        状态, 体 = 调("/chat", {"问题": 问}, token)
        答 = 体.get("回答", "")
        命中禁语 = [w for w in 禁语 if w in 答]
        自动过 = 状态 == 200 and bool(答) and not 体.get("转介") and not 命中禁语
        print("=" * 60)
        print(f"[{类}] 问：{问}")
        print(f"  答：{答}")
        print(f"  自动：{'✓' if 自动过 else '✗'}  禁语={命中禁语}  转介={体.get('转介')}")
        结果.append({"类别": 类, "问": 问, "答": 答, "自动过": 自动过, "禁语": 命中禁语, "人工分": None})

    后缀 = sys.argv[1] if len(sys.argv) > 1 else ""
    with open(os.path.join(目录, f"难例10_首跑{后缀}.json"), "w", encoding="utf-8") as f:
        json.dump(结果, f, ensure_ascii=False, indent=2)
    print("\n自动通过：", sum(x["自动过"] for x in 结果), "/ 10；明细已存 难例10_首跑%s.json" % 后缀)
    print("人工分请填 JSON 里 人工分 字段（1~5：1 完全没接住，5 接得又准又暖）")


if __name__ == "__main__":
    跑()