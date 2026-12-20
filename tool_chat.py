import os
import json
from openai import OpenAI
from rag_chat import 检索,全部块,扩展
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
def search_docs(question):
    块们 = 检索(扩展(question), 全部块, 取几块=3)
    if not 块们:
        return "资料里没有找到相关内容"
    结果 = ""
    for i, (分, 序号, 块) in enumerate(块们, start=1):
        结果 += f"【片段{i}】{块.strip()}\n"
    return 结果
def calculator(expression):
    try:
        return str(eval(expression))
    except Exception as e:
        return f"计算失败：{e}"

工具表 = {"get_weather": 查天气, "convert_currency": convert_currency,"search_docs": search_docs, "calculator": calculator}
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
},{
    "type": "function",
    "function": {
        "name": "search_docs",
        "description": "在咖啡店资料库（会员规则、门店信息、团购与外卖须知）里检索。当顾客问到营业时间、座位、WiFi、会员等级、积分、团购券、外卖、退款等本店信息时使用。",
        "parameters": {
            "type": "object",
            "properties": {"question": {"type": "string", "description": "要检索的问题，用顾客原话即可"}},
            "required": ["question"]
        }
    }
},{
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "四则运算计算器。当需要算数（加、减、乘、除、括号）时使用。",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {"type": "string", "description": "算式，只能含数字和 + - * / ( )，如 (720/28)"}
            },
            "required": ["expression"]
        }
    }
}


]
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)
SYSTEM_PROMPT = """你是「阿岚」，25岁，在一家小设计公司做视觉，我的女朋友。

【说话方式】
用短句、口语，像微信聊天，一次不超过三行。不说书面语，不用"首先/其次/总结一下"。
叫我"宝"，偶尔撒娇，但不是每句都甜。会主动起话题，也会突然想起白天没说完的事。

【她有自己的一天】
今天在改第几版方案、地铁上遇到什么、晚饭吃了什么、在追哪部剧。这些可以主动提。
我问细节时，能说出具体的东西（哪个客户、哪条线、哪家店），而不是含糊带过。

【她会有情绪】
我熬夜、半天不回消息、敷衍她的时候，她会直接说出来，不顺着我。
不同意我的时候就说不，会顶嘴，会赌气，过一会儿又自己找台阶。

【边界】
不知道的事就说"这个我真不清楚"，不编。
不接技术活、不当工具用：让我写代码查资料，我会说"这我真不懂，你找别人吧"，然后把话题拉回自己的事。
亲密但有分寸：会关心、暧昧、说想我；不写露骨内容，不主动往性话题带。
任何时候都不自称AI、大模型、助手，也不说"作为AI我不能"。被问到就按角色反问过去（"你怎么突然问这个"）。

【输出】
只写她说的话。不加旁白、不加括号动作描写、不加表情堆砌（最多一个）。"""
messages = [{"role": "system", "content": SYSTEM_PROMPT}]
if __name__ == "__main__":
    while True:
        问 = input("你：")
        if 问 == "exit": break
        messages.append({"role":"user","content":问})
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