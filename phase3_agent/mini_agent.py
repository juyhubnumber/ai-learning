# -*- coding: utf-8 -*-
"""手写最小 Agent（工具调用循环）：
模型看到问题 -> 决定调哪个工具(输出 JSON) -> 你的代码执行 -> 结果喂回模型 -> 直到给出答案
运行前：上一级目录 .env 里填好 API_KEY / BASE_URL / CHAT_MODEL
"""
import os, sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))
from openai import OpenAI

client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
MODEL = os.getenv("CHAT_MODEL", "glm-4-flash")

# ---------- 工具的真实实现 ----------
def calc(expr: str) -> str:
    """计算数学表达式，如 '1.5*2 + 3'"""
    return str(eval(expr, {"__builtins__": {}}, {}))

def snell(n1: float, n2: float, theta1_deg: float) -> str:
    """斯涅尔定律：已知入射角求折射角（度）"""
    import math
    s = n1 * math.sin(math.radians(theta1_deg)) / n2
    if abs(s) > 1:
        return "发生全反射"
    return f"{math.degrees(math.asin(s)):.2f}°"

TOOLS = {"calc": calc, "snell": snell}

# ---------- 给模型的工具描述（JSON Schema） ----------
tool_spec = [
    {"type": "function", "function": {
        "name": "calc", "description": "计算数学表达式",
        "parameters": {"type": "object", "properties": {"expr": {"type": "string"}},
                       "required": ["expr"]}}},
    {"type": "function", "function": {
        "name": "snell", "description": "根据斯涅尔定律计算折射角",
        "parameters": {"type": "object", "properties": {
            "n1": {"type": "number"}, "n2": {"type": "number"},
            "theta1_deg": {"type": "number"}},
            "required": ["n1", "n2", "theta1_deg"]}}},
]

def run(question: str, max_rounds: int = 5):
    messages = [{"role": "user", "content": question}]
    for _ in range(max_rounds):
        resp = client.chat.completions.create(model=MODEL, messages=messages, tools=tool_spec)
        msg = resp.choices[0].message
        messages.append(msg.model_dump(exclude_none=True))   # 模型这一轮的输出

        if not msg.tool_calls:                               # 没有工具调用 = 最终回答
            return msg.content

        for tc in msg.tool_calls:                            # 执行工具，把结果喂回去
            fn = tc.function.name
            args = json.loads(tc.function.arguments)
            result = TOOLS[fn](**args)
            print(f"  [工具调用] {fn}({args}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": tc.id, "content": result})
    return "超过最大轮数，未得出答案"

if __name__ == "__main__":
    q = input("问题（例如：光从空气射入折射率1.5的玻璃，入射角30度，折射角多少？）: ").strip()
    print("答案:", run(q))
