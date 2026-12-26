# -*- coding: utf-8 -*-
"""里程碑二：命令行多轮对话机器人（流式输出）
运行前：把上一级目录的 .env.example 复制为 .env 并填入 API_KEY
"""
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))

from openai import OpenAI

client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
model = os.getenv("CHAT_MODEL", "glm-4-flash")

# 多轮对话的核心：维护一个 messages 列表，每次把历史全部带上
messages = [{"role": "system", "content": "你是一个乐于助人的助手，回答简洁。"}]

print("聊天开始（输入 q 退出）")
while True:
    user = input("\n你: ").strip()
    if user in ("q", "quit", "exit"):
        break
    messages.append({"role": "user", "content": user})

    print("AI: ", end="", flush=True)
    resp = client.chat.completions.create(model=model, messages=messages, stream=True)
    reply = ""
    for chunk in resp:                       # 流式：边生成边打印
        delta = chunk.choices[0].delta.content or ""
        print(delta, end="", flush=True)
        reply += delta
    print()
    messages.append({"role": "assistant", "content": reply})
