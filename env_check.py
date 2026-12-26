# -*- coding: utf-8 -*-
"""环境自检：运行 python env_check.py 看所有工具是否就绪"""
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

print("Python:", sys.version.split()[0])
for mod, name in [("requests", "网络请求"), ("openai", "大模型SDK"),
                  ("gradio", "网页界面"), ("faiss", "向量检索"),
                  ("pypdf", "PDF解析"), ("numpy", "数值计算"),
                  ("dotenv", "环境变量")]:
    try:
        m = __import__(mod)
        print(f"  [OK] {name:8s} {mod} {getattr(m, '__version__', '')}")
    except ImportError:
        print(f"  [缺失] {name:8s} {mod}  -> pip install {mod}")
print("检查完毕")
