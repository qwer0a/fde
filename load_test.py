from concurrent.futures import ThreadPoolExecutor
import requests
import time
地址 = "http://127.0.0.1:8000"
def 打一个chat(问题):
    """发一次 /chat，返回 (状态码, 耗时秒)；出错也不崩，记下来"""
    开始 = time.time()
    try:
        响应 = requests.post(地址 + "/chat", json={"问题": 问题}, timeout=60)
        耗时 = round(time.time() - 开始, 1)
        降级 = 响应.json().get("降级", False) if 响应.status_code == 200 else False
        return (响应.status_code, 耗时,降级)
    except Exception as 错:
        return (f"出错:{type(错).__name__}", round(time.time() - 开始, False))
def 打一个health(_):
    响应 = requests.get(地址 + "/health", timeout=10)
    return 响应.status_code
if __name__ == "__main__":
    # 第 1 波：/health 20 并发
    开始 = time.time()
    with ThreadPoolExecutor(max_workers=20) as 池:
        health结果 = list(池.map(打一个health, range(20)))
    用时 = time.time() - 开始
    print(f"/health 20并发: 成功 {health结果.count(200)}/20, 总耗时 {用时:.2f}s")

    # 第 2 波：/chat 5 并发
    开始 = time.time()
    with ThreadPoolExecutor(max_workers=20) as 池:
        chat结果 = list(池.map(打一个chat, ["你好"] * 20))
    用时 = time.time() - 开始
    成功 = sum(1 for 状态, 耗时, 降级 in chat结果 if 状态 == 200)
    降级数 = sum(1 for 状态, 耗时, 降级 in chat结果 if 降级)
    耗时们 = [耗时 for 状态, 耗时, 降级 in chat结果]
    print(f"/chat 5并发: 成功 {成功}/5, 总耗时 {用时:.1f}s")
    for 状态, 耗时, 降级 in chat结果:
        print(f"  状态={状态}  耗时={耗时}s")