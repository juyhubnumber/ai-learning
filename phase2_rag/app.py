# -*- coding: utf-8 -*-
"""把 mini_rag 包成网页：python app.py 后浏览器打开 http://127.0.0.1:7860
部署到 HuggingFace Spaces 时：把本文件改名为 app.py 上传，requirements.txt 写依赖即可
"""
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

import gradio as gr
from mini_rag import build_index, ask

PDF = sys.argv[1] if len(sys.argv) > 1 else "test.pdf"
INDEX, CHUNKS = build_index(PDF)

def qa(question):
    if not question.strip():
        return "", ""
    answer, sources = ask(INDEX, CHUNKS, question)
    src_text = "\n\n---\n\n".join(s[:200] for s in sources)
    return answer, src_text

demo = gr.Interface(
    fn=qa,
    inputs=gr.Textbox(label="你的问题", placeholder="例如：迈克耳孙干涉仪为什么会出现等倾条纹？"),
    outputs=[gr.Textbox(label="回答", lines=8), gr.Textbox(label="检索到的片段", lines=8)],
    title="光电实验预习助手（RAG 演示）",
    description="上传讲义的本地问答助手：回答只基于资料内容，并展示来源片段。",
)
demo.launch()   # 浏览器访问 http://127.0.0.1:7860
