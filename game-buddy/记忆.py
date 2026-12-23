import json
import os
from datetime import datetime

目录 = os.path.dirname(os.path.abspath(__file__))
记忆文件 = os.path.join(目录, "memory.json")

最多条数 = 25      # 缓冲上限：攒够 25 条才压一次，避免每来一条就调一次模型
压后留 = 20        # 压完只留最近 20 条
摘要字数上限 = 120


def 读全部() -> dict:
    if not os.path.exists(记忆文件):
        return {}
    with open(记忆文件, "r", encoding="utf-8") as f:
        return json.load(f)


def 写全部(表: dict) -> None:
    with open(记忆文件, "w", encoding="utf-8") as f:
        json.dump(表, f, ensure_ascii=False, indent=2)


def 摘要文本(记忆: dict) -> str:
    """摘要兼容两种格式：旧数据是 list，新数据是 str。"""
    摘 = 记忆.get("摘要", "")
    return "；".join(摘) if isinstance(摘, list) else (摘 or "")


def 读记忆(用户: str) -> dict:
    表 = 读全部()
    return 表.get(用户, {"摘要": "", "记录": []})


def 压摘要(旧摘要: str, 新条: list) -> str:
    """把旧摘要 + 新条目压成不超过 120 字的要点；模型挂了就退回拼接。"""
    内容 = "；".join(新条)
    try:
        from openai import OpenAI
        c = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                   base_url="https://api.deepseek.com", timeout=15, max_retries=1)
        r = c.chat.completions.create(
            model="deepseek-flash",
            messages=[
                {"role": "system", "content": f"你是记忆压缩器。把旧摘要和新条目合并成一条不超过{摘要字数上限}字的中文要点，保留姓名、昵称、玩什么位置/英雄、关键事件；不要编造，没有的不要补。"},
                {"role": "user", "content": f"旧摘要：{旧摘要 or '（空）'}\n新条目：{内容}"},
            ])
        压 = (r.choices[0].message.content or "").strip()
        if 压:
            return 压
    except Exception as e:
        print("压缩失败，退回拼接：", type(e).__name__, e)
    拼 = (旧摘要 + "；" if 旧摘要 else "") + 内容
    return 拼[:300]


def 记一条(用户: str, 内容: str) -> None:
    表 = 读全部()
    记忆 = 表.setdefault(用户, {"摘要": "", "记录": []})
    记忆["摘要"] = 摘要文本(记忆)
    记忆["记录"].append({"时间": datetime.now().strftime("%Y-%m-%d %H:%M"), "内容": 内容})
    # 超过 25 条：把多出来的旧条目一次压进摘要，只留最近 20 条
    if len(记忆["记录"]) > 最多条数:
        旧的 = 记忆["记录"][: len(记忆["记录"]) - 压后留]
        记忆["摘要"] = 压摘要(记忆["摘要"], [x["内容"] for x in 旧的])
        记忆["记录"] = 记忆["记录"][-压后留:]
    写全部(表)


def 拼记忆文本(用户: str) -> str:
    记忆 = 读记忆(用户)
    摘要 = 摘要文本(记忆)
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
    调用次数 = {"n": 0}
    原压 = 压摘要

    def 计数压(*a):
        调用次数["n"] += 1
        return 原压(*a)

    压摘要 = 计数压
    # 清空测试用旧数据
    if os.path.exists(记忆文件):
        os.remove(记忆文件)

    print("[1] 新用户记忆文本:", repr(拼记忆文本("小美")))

    记一条("阿杰", "我叫阿杰，玩打野，喜欢别人叫我杰哥")
    for i in range(1, 40):
        记一条("阿杰", f"第{i}次来吐槽：排位又连输")
        if i == 24:
            print("  记到 25 条时压缩调用次数:", 调用次数["n"])

    记忆 = 读记忆("阿杰")
    print("[2] 记了 40 条后 记录条数:", len(记忆["记录"]), "| 压缩总共调用:", 调用次数["n"], "次（40 条只该压 2 次）")
    print("[3] 摘要长度(字):", len(记忆["摘要"]), "≤ 上限", 摘要字数上限)
    print("[3] 摘要内容:", 记忆["摘要"])
    文本 = 拼记忆文本("阿杰")
    print("[4] 还记着名字吗:", "阿杰" in 文本, "| 打野:", "打野" in 文本)
    print("[5] 拼进提示词的文本(前150字):")
    print(文本[:150])
    print("[6] 旧格式(list 摘要)兼容:", 摘要文本({"摘要": ["a", "b"]}))