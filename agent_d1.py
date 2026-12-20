import os, json
from openai import OpenAI
from rag_chat import 文档们, 切块, 扩展, 检索
from tool_chat import tools,执行工具
def 写日志(内容):
    with open("agent_log.txt", "a", encoding="utf-8") as f:
        f.write(内容 + "\n")

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)

全部块 = []
for 文本 in 文档们:
    全部块 += 切块(文本, 大小=200, 重叠=20)      # 用你评测里最好的那档
SYSTEM_PROMPT = "你是咖啡店的黑猫助手。顾客问到本店信息（会员、积分、营业时间、座位、WiFi、团购、外卖、退款）时，必须先调用 search_docs 查资料再回答，资料里没有就说没有；问到天气、汇率就用对应工具。"
messages = [{"role": "system", "content": SYSTEM_PROMPT}]
if __name__ == "__main__":
    while True:
        问 = input("你：")
        if 问 == "exit": break
        messages.append({"role":"user","content":问})
        轮数 = 0
        已用token = 0
        已调用 = set()
        while True:
            轮数 += 1
            print(f"--- 第 {轮数} 轮 ---")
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
            已用token += response.usage.total_tokens
            if 已用token > 3000:
                print(f"⚠️ token 超预算（{已用token}），强制停止")
                del messages[之前长度:]
                break
            之前长度 = len(messages)
            messages.append(回复)
            if not 回复.tool_calls:
                print(回复.content)
                break
            for 调用 in 回复.tool_calls:
                print(f"  → 模型要求调用：{调用.function.name}({调用.function.arguments})")
                键 = (调用.function.name, 调用.function.arguments)
                if 键 in 已调用:
                    print("  ⚠️ 重复调用：", 键)
                    结果 = 执行工具(调用) + "\n（注意：这个一模一样的调用刚才已经过一次了，结果不变，不要重复。）"
                else:
                    已调用.add(键)
                    结果 = 执行工具(调用)
                messages.append({"role":"tool", "tool_call_id":调用.id, "content":结果})
                写日志(f"轮{轮数} | {调用.function.name} | {调用.function.arguments[:60]} | {结果[:30]}")
            