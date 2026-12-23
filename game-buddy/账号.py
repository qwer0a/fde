import hashlib
import json
import os
import secrets

# users.json 存在本文件同目录
目录 = os.path.dirname(os.path.abspath(__file__))
用户文件 = os.path.join(目录, "users.json")

# token -> 用户名（放内存，重启服务要重新登录，可接受）
令牌表 = {}


def 读用户() -> dict:
    if not os.path.exists(用户文件):
        return {}
    with open(用户文件, "r", encoding="utf-8") as f:
        return json.load(f)


def 写用户(表: dict) -> None:
    with open(用户文件, "w", encoding="utf-8") as f:
        json.dump(表, f, ensure_ascii=False, indent=2)


def 算哈希(密码: str, 盐: str) -> str:
    # 盐拼在密码前面再哈希，同样的密码不同盐 → 结果完全不同
    return hashlib.sha256((盐 + 密码).encode("utf-8")).hexdigest()


def 注册(用户名: str, 密码: str) -> str:
    if not 用户名 or not 密码:
        return "用户名和密码都不能为空。"
    if len(密码) < 4:
        return "密码至少 4 位。"
    表 = 读用户()
    if 用户名 in 表:
        return "这个用户名已经有人用了，换一个吧。"
    盐 = secrets.token_hex(16)
    表[用户名] = {"盐": 盐, "哈希": 算哈希(密码, 盐)}
    写用户(表)
    return "注册成功，去登录吧。"


def 登录(用户名: str, 密码: str):
    表 = 读用户()
    if 用户名 not in 表:
        return None
    记录 = 表[用户名]
    if 算哈希(密码, 记录["盐"]) != 记录["哈希"]:
        return None
    token = secrets.token_hex(16)
    令牌表[token] = 用户名
    return token


def 验证(token: str):
    return 令牌表.get(token)


if __name__ == "__main__":
    print("[1] 注册阿杰:", 注册("阿杰", "123456"))
    print("[1] 重复注册:", 注册("阿杰", "abcdef"))
    print("[2] 密码太短:", 注册("小美", "12"))
    print("[3] 登录错密码:", 登录("阿杰", "000000"))
    token = 登录("阿杰", "123456")
    print("[4] 登录对密码拿到 token:", token[:8] + "..." if token else None)
    print("[4] 验证这个 token:", 验证(token))
    print("[5] 验证乱写的 token:", 验证("乱写的"))
    print("[6] users.json 里存的:")
    print(open(用户文件, encoding="utf-8").read())