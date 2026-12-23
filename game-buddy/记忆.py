import json
import os
from datetime import datetime

目录 = os.path.dirname(os.path.abspath(__file__))
记忆文件 = os.path.join(目录, "memory.json")

最多条数 = 20


def 读全部() -> dict:
    if not os.path.exists(记忆文件):
        return {}
    with open(记忆文件, "r", encoding="utf-8") as f:
        return json.load(f)


def 写全部(表: dict) -> None:
    with open(记忆文件, "w", encoding="utf-8") as f:
        json.dump(表, f, ensure_ascii=False, indent=2)


def 读记忆(用户: str) -> dict:
    表 = 读全部()
    return 表.get(用户, {"摘要": [], "记录": []})


def 记一条(用户: str, 内容: str) -> None:
    表 = 读全部()
    记忆 = 表.setdefault(用户, {"摘要": [], "记录": []})
    记忆["记录"].append({"时间": datetime.now().strftime("%Y-%m-%d %H:%M"), "内容": 内容})
    # 超过 20 条：最旧的折进摘要（先直接拼接，不做模型摘要）
    if len(记忆["记录"]) > 最多条数:
        旧的 = 记忆["记录"][: len(记忆["记录"]) - 最多条数]
        记忆["摘要"].extend(x["内容"] for x in 旧的)
        记忆["记录"] = 记忆["记录"][-最多条数:]
    写全部(表)


def 拼记忆文本(用户: str) -> str:
    记忆 = 读记忆(用户)
    摘要 = "；".join(记忆["摘要"])
    最近 = "；".join(x["内容"] for x in 记忆["记录"])
    段 = []
    if 摘要:
        段.append("以前记下的：" + 摘要)
    if 最近:
        段.append("最近聊的：" + 最近)
    if not 段:
        return ""
    return "【你记得这个用户】" + "\n".join(段)


if __name__ == "__main__":
    # 清空测试用旧数据
    if os.path.exists(记忆文件):
        os.remove(记忆文件)

    print("[1] 新用户记忆文本:", repr(拼记忆文本("小美")))

    记一条("阿杰", "我叫阿杰，玩打野，喜欢别人叫我杰哥")
    for i in range(1, 25):
        记一条("阿杰", f"第{i}次来吐槽：排位又连输")

    记忆 = 读记忆("阿杰")
    print("[2] 记了25条后 记录条数:", len(记忆["记录"]), "摘要条号:", len(记忆["摘要"]))
    print("[3] 摘要前3条:", 记忆["摘要"][:3])
    print("[4] 最近记录第一条:", 记忆["记录"][0]["内容"])
    文本 = 拼记忆文本("阿杰")
    print("[5] 拼进提示词的文本(前120字):")
    print(文本[:120])
    print("[6] 还能想起名字吗:", "阿杰" in 文本, "| 打野:", "打野" in 文本)