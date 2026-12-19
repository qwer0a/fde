import os
import json
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)

def 执行工具(调用):
    try:
        函数 = 工具表[调用.function.name]
        参数 = json.loads(调用.function.arguments)
        return 函数(**参数)
    except Exception as e:
        return f"工具执行失败：{type(e).__name__}: {e}"

def 查天气(city):
    if city not in ("重庆", "北京", "上海"):
        raise ValueError(f"未知城市：{city}")
    return "晴，28度"
def convert_currency(amount, from_currency, to_currency):
    if from_currency == "USD" and to_currency == "CNY":
        return f"{amount} 美元 ≈ {amount * 7.2:.2f} 人民币"
    return "不支持的币种"

工具表 = {"get_weather": 查天气, "convert_currency": convert_currency}

tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "查询某个城市今天的天气。当用户问到某地天气、气温、穿什么时使用。",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {"type": "string", "description": "城市名，如 重庆"}
            },
            "required": ["city"]
        }
    }
},
{
    "type": "function",
    "function": {
        "name": "convert_currency",
        "description": "把一种货币换成另一种货币。当用户问到汇率、多少钱换多少时使用。",
        "parameters": {
            "type": "object",
            "properties": {
                "amount": {"type": "number", "description": "金额"},
                "from_currency": {"type": "string", "description": "原货币，如 USD"},
                "to_currency": {"type": "string", "description": "目标货币，如 CNY"}
            },
            "required": ["amount", "from_currency", "to_currency"]
        }
    }
}
]

messages = [{"role": "user", "content": "重庆今天多少度？穿什么？"}]

测试 = [
    "成都今天多少度？",
    "100 美元能换多少人民币？",
    "你好，你是谁？",
    "火星今天多少度?",
    "重庆今天天气怎么样？另外 200 美元换多少人民币？",
]

for 问句 in 测试:
    messages = [{"role": "user", "content": 问句}]
    print("问题：", 问句)
    轮数 = 0
    while True:
        轮数 += 1
        if 轮数 > 5:
            print("超过最大轮数，强制停止")
            break
        response = client.chat.completions.create(
            model="deepseek-flash",
            messages=messages,
            stream=False,
            tools=tools,
        )
        回复 = response.choices[0].message
        messages.append(回复)
        if not 回复.tool_calls:
            print(回复.content)
            break
        for 调用 in 回复.tool_calls:
            print(f"  → 模型要求调用：{调用.function.name}({调用.function.arguments})")
            结果 = 执行工具(调用)
            messages.append({"role": "tool", "tool_call_id": 调用.id, "content": 结果})
