import os, json
from openai import OpenAI
from rag_chat import 文档们, 切块, 扩展, 检索
from tool_chat import tools,执行工具,工具表
def 规划(问题):
    消息 = [
        {"role": "system", "content":
         "你是任务规划器。针对用户问题，列出要调用的工具步骤。"
         "只输出 JSON 数组，不要解释，不要 Markdown 代码块。格式："
         '[{"步骤":1,"工具":"工具名","参数":{...},"目的":"一句话"}]'},
        {"role": "user", "content": 问题},
    ]
    response = client.chat.completions.create(model="deepseek-flash", messages=消息, stream=False)
    return response.choices[0].message.content

client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)
for 问 in ["会员消费 1500 元，每 1 元 1 积分，一共多少积分？",
          "100 美元换成人民币，能买几杯 28 元的咖啡？"]:
    print("问题：", 问)
    print(规划(问))
    print("=" * 40)
import json
def 执行计划(问题):
    计划文本 = 规划(问题)
    计划 = json.loads(计划文本)
    for 步 in 计划:
        print("步骤", 步["步骤"], "→", 步["工具"], 步["参数"], "（目的：", 步["目的"], "）")
        函数 = 工具表[步["工具"]]     # 你的工具表要从 tool_chat import 或自己建
        结果 = 函数(**步["参数"])
        print("   结果：", 结果)
