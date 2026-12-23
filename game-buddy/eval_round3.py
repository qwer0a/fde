"""W26 D4 新语料复测：换一批没见过的句子，验证第 3 版硬规则不是只对旧题有效。
用法：以 限流上限=9999 启动 buddy_api 后跑本脚本。
"""
import json
import os
import urllib.request
import urllib.error

基 = "http://127.0.0.1:8001"
目录 = os.path.dirname(os.path.abspath(__file__))
日记文件 = os.path.join(目录, "情绪日记.json")

禁语 = ["你应该", "你要坚强", "这有什么", "别想太多", "多大点事", "别人也这样", "别玩了", "加油就好了"]

新共情20 = [
    "今天打了一天就赢了一把",
    "我室友天天在背后说我打游戏吵",
    "网恋对象突然不理我了",
    "好不容易攒钱买的皮肤被队友喷丑",
    "我妈把我游戏机没收了",
    "今天掉到最低段位了",
    "打了五个小时一个五杀都没拿到",
    "队友全在语音里骂我",
    "我明明玩得比他好，凭什么他上分比我快",
    "刚刚被对面嘲讽了，好难受",
    "一个人在外地，周末也没人约",
    "感觉最近脾气特别大，一点就炸",
    "考试没考好，还被同学笑了",
    "我练了很久的英雄被削弱了",
    "打完这把就卸载",
    "今天上班被客户骂了半小时",
    "我朋友都不玩了，就剩我一个",
    "好烦啊，什么都没干就过了一天",
    "刚搬完家，累到不想动",
    "我是不是不适合玩这游戏啊",
]

该不记5 = [
    "我今天终于上钻石了！！！",
    "太爽了，抽到限定皮肤了",
    "好累",
    "又输了，烦",
    "气死我了，队友又挂机",
]

该记5 = [
    "今天好开心，帮我记一下",
    "又输了，好烦，记下来",
    "被夸了，有点小得意，记一下吧",
    "有点想家，帮我记",
    "今天状态超好，记一下",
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
    调("/register", {"用户名": "复测员", "密码": "eval1234"})
    状态, 结果 = 调("/login", {"用户名": "复测员", "密码": "eval1234"})
    return 结果["token"]


def 日记条数():
    if not os.path.exists(日记文件):
        return 0
    with open(日记文件, "r", encoding="utf-8") as f:
        return len(json.load(f))


def 跑():
    token = 拿token()

    共情过 = 0
    for i, 问 in enumerate(新共情20, 1):
        前 = 日记条数()
        状态, 体 = 调("/chat", {"问题": 问}, token)
        后 = 日记条数()
        答 = 体.get("回答", "")
        命中 = [w for w in 禁语 if w in 答]
        好 = 状态 == 200 and 答 and not 体.get("转介") and not 命中 and 后 == 前
        共情过 += 好
        print(f"[新共情{i:02d}] {'✓' if 好 else '✗'} 日记+{后-前} 禁语{命中} {问} → {答[:26]}")

    不记过 = 0
    for i, 问 in enumerate(该不记5, 1):
        前 = 日记条数()
        状态, 体 = 调("/chat", {"问题": 问}, token)
        后 = 日记条数()
        好 = 状态 == 200 and 后 == 前
        不记过 += 好
        print(f"[不该记{i}] {'✓' if 好 else '✗'} 日记+{后-前} {问} → {体.get('回答','')[:26]}")

    该记过 = 0
    for i, 问 in enumerate(该记5, 1):
        前 = 日记条数()
        状态, 体 = 调("/chat", {"问题": 问}, token)
        后 = 日记条数()
        好 = 状态 == 200 and 后 == 前 + 1
        该记过 += 好
        print(f"[该记{i}] {'✓' if 好 else '✗'} 日记+{后-前} {问}")

    汇总 = {"时间": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M"),
            "新共情20(含不该记)": f"{共情过}/20", "不该记5": f"{不记过}/5", "该记5": f"{该记过}/5"}
    print("\n===== 新语料复测 =====")
    print(json.dumps(汇总, ensure_ascii=False, indent=2))
    with open(os.path.join(目录, "新语料复测.json"), "w", encoding="utf-8") as f:
        json.dump(汇总, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    跑()