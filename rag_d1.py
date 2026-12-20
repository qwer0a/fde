import os
from openai import OpenAI
client = OpenAI(api_key=os.environ.get("DEEPSEEK_API_KEY"),
                base_url="https://api.deepseek.com", timeout=15, max_retries=1)
资料 = """
【飞鱼咖啡店 会员规则】
1. 会员分三级：铜鱼（年消费满 200 元）、银鱼（满 800 元）、金鱼（满 2000 元）。
2. 消费 1 元积 1 分，100 分可抵 10 元；银鱼双倍积分，金鱼三倍。
3. 每周二所有会员到店咖啡第二杯半价；金鱼周一也能享受第二杯半价。
4. 会员积分有效期为 365 天，到期未使用自动清零。
5. 金鱼会员每年生日月可免费领取一杯任意饮品。
"""
def 问(问题, 带资料):
    if 带资料:
        System_prompt = "你是咖啡店客服。只能根据下面的资料回答；资料里没有的，明确回答「资料里没有提到」，不要编。\n\n资料：\n" + 资料
    else:
        System_prompt = "你是咖啡店客服。"
    response = client.chat.completions.create(
        model="deepseek-flash",
        messages=[
            {"role": "system", "content": System_prompt},
            {"role": "user", "content": 问题},
        ],
        stream=False,
    )
    return response.choices[0].message.content
问题们 = ["银鱼会员积分怎么算？",
       "我去年消费了 1500 元，是几级会员？积分换钱能换多少？",
       "店里有 Wi-Fi 吗？密码多少？"
]
for 问题 in 问题们:
    print("=" * 30)
    print("问题：", 问题)
    print("【不带资料】", 问(问题, False))
    print("【带资料】", 问(问题, True))