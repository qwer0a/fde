import os, json
from openai import OpenAI
from tool_chat import tools, 执行工具
from rag_chat import 文档们, 切块, 扩展, 检索

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)

全部块 = []
for 文本 in 文档们:
    全部块 += 切块(文本, 大小=200, 重叠=20)

SYSTEM = "你是咖啡店的黑猫助手。顾客问到本店信息（会员、积分、营业时间、座位、WiFi、团购、外卖、退款）时，必须先调用 search_docs 查资料再回答，资料里没有就说没有；问到天气、汇率就用对应工具。"

def 跑(问):
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": 问}]
    工具序列 = []
    轮数 = 0
    while True:
        轮数 += 1
        if 轮数 > 5:
            return "（超轮数）", 工具序列, 轮数
        response = client.chat.completions.create(
            model="deepseek-flash", messages=messages, stream=False, tools=tools)
        回复 = response.choices[0].message
        messages.append(回复)
        if not 回复.tool_calls:
            return 回复.content, 工具序列, 轮数
        for 调用 in 回复.tool_calls:
            工具序列.append(调用.function.name)
            结果 = 执行工具(调用)
            messages.append({"role": "tool", "tool_call_id": 调用.id, "content": 结果})
测试 = [
    ("金卡会员需要多少积分？", "search_docs", "2000"),
    ("门店几点关门？", "search_docs", "22"),        # 周二/周末…看它答哪天
    ("重庆今天多少度？", "get_weather", "28"),
    ("100 美元换多少人民币？", "convert_currency", "720"),
    ("会员消费 1500 元，每 1 元 1 积分，一共多少积分？", "calculator", "1500"),
    ("100 美元换成人民币能买几杯 28 元的咖啡？", "calculator", "25"),
    ("门店周一到周五营业多少小时？", "calculator", "13"),
    ("你们招人吗？", "search_docs", "没有"),          # 拒答
    ("有停车位吗？", "search_docs", "没有"),
    ("你好", None, ""),                              # 应零工具
    ("帮我算一下 (23+19)*3", "calculator", "126"),
    ("外卖漏洒了怎么办？", "search_docs", "半小时"),
]

命中 = 0
for 问, 期望工具, 判据 in 测试:
    回答, 工具序列, 轮 = 跑(问)
    对 = (判据 in 回答) if 判据 else True
    命中 += 对
    print(f"{'✅' if 对 else '❌'} {问}")
    print(f"   工具：{工具序列} | 轮数：{轮} | 答：{回答[:50].strip()}")
print(f"总命中 {命中}/{len(测试)}")
