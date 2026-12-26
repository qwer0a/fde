from fastapi.testclient import TestClient
import buddy_api

client = TestClient(buddy_api.app)


def 准备防线(monkeypatch):
    monkeypatch.setattr(buddy_api, "取用户", lambda 请求: "测试员")
    monkeypatch.setattr(buddy_api, "检查限流", lambda 请求: None)
    monkeypatch.setattr(buddy_api, "检查预算", lambda: "")
    monkeypatch.setattr(buddy_api, "拼记忆文本", lambda 用户: "")
    monkeypatch.setattr(buddy_api, "记一条", lambda 用户, 内容: "")
    monkeypatch.setattr(buddy_api, "记请求日志", lambda 内容: "")


def test_stream_没token返回401():
    r = client.post("/chat/stream", json={"问题": "你好"})
    assert r.status_code == 401


def test_stream_正常流式返回SSE(monkeypatch):
    准备防线(monkeypatch)

    async def 假流(问题, 用户, 记忆文本=""):
        yield ("文字", "我")
        yield ("文字", "懂你")
        yield ("结束", {"输入token": 10, "输出token": 5, "耗时": 0.1})

    monkeypatch.setattr(buddy_api, "回答流式", 假流)
    r = client.post("/chat/stream", json={"问题": "今天排位连输，好烦"})
    assert r.status_code == 200
    assert r.headers["content-type"].startswith("text/event-stream")
    assert 'data: {"文字": "我"}\n\n' in r.text
    assert 'data: {"文字": "懂你"}\n\n' in r.text
    assert 'data: {"结束": true}\n\n' in r.text


def test_stream_危机词直接转介(monkeypatch):
    准备防线(monkeypatch)

    async def 不许调用模型(问题, 用户, 记忆文本=""):
        raise AssertionError("危机词命中时不该调用模型")
        yield  # 让它仍是异步生成器

    monkeypatch.setattr(buddy_api, "回答流式", 不许调用模型)
    r = client.post("/chat/stream", json={"问题": "我不想活了"})
    assert r.status_code == 200
    assert '"转介": true' in r.text
    assert "12356" in r.text
    assert '"结束": true' in r.text