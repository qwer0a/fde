FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
COPY 账号.py 记忆.py buddy_tools.py buddy_agent.py buddy_api.py voice.html ./
ENV PYTHONIOENCODING=utf-8 TZ=Asia/Shanghai
EXPOSE 8000
CMD ["uvicorn", "buddy_api:app", "--host", "0.0.0.0", "--port", "8000"]