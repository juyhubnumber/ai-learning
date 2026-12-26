# -*- coding: utf-8 -*-
"""手写 RAG 最小实现（约 100 行）：
PDF -> 分块 -> 向量化 -> FAISS 检索 -> 拼接提示词 -> 模型回答
用法：python mini_rag.py 你的讲义.pdf
运行前：上一级目录 .env 里填好 API_KEY / BASE_URL / CHAT_MODEL / EMBED_MODEL
"""
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from dotenv import load_dotenv
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"))

import numpy as np
import faiss
from pypdf import PdfReader
from openai import OpenAI

client = OpenAI(api_key=os.getenv("API_KEY"), base_url=os.getenv("BASE_URL"))
CHAT_MODEL = os.getenv("CHAT_MODEL", "glm-4-flash")
EMBED_MODEL = os.getenv("EMBED_MODEL", "embedding-3")

# ---------- 1. 读 PDF ----------
def load_text(pdf_path):
    reader = PdfReader(pdf_path)
    return "\n".join((page.extract_text() or "") for page in reader.pages)

# ---------- 2. 分块（每块 500 字，重叠 50 字防止切断语义） ----------
def split_chunks(text, size=500, overlap=50):
    chunks = []
    for i in range(0, len(text), size - overlap):
        c = text[i:i + size].strip()
        if len(c) > 20:
            chunks.append(c)
    return chunks

# ---------- 3. 向量化（调 embedding 接口，分批） ----------
def embed(texts):
    vecs = []
    for i in range(0, len(texts), 32):
        resp = client.embeddings.create(model=EMBED_MODEL, input=texts[i:i + 32])
        vecs.extend([d.embedding for d in resp.data])
    arr = np.array(vecs, dtype="float32")
    # 归一化后，内积 = 余弦相似度
    arr /= np.linalg.norm(arr, axis=1, keepdims=True) + 1e-8
    return arr

# ---------- 4. 建向量库 ----------
def build_index(pdf_path):
    text = load_text(pdf_path)
    chunks = split_chunks(text)
    vecs = embed(chunks)
    index = faiss.IndexFlatIP(vecs.shape[1])   # 内积检索
    index.add(vecs)
    print(f"已入库：{len(chunks)} 个片段，向量维度 {vecs.shape[1]}")
    return index, chunks

# ---------- 5. 检索 + 回答 ----------
def ask(index, chunks, question, top_k=3):
    qv = embed([question])
    _, ids = index.search(qv, top_k)           # 找最相似的 top_k 块
    context = "\n\n".join(f"[片段{i+1}] {chunks[i]}" for i in ids[0])
    prompt = (
        "请只根据下面的资料回答问题，资料里没有的内容就回答“资料中未提及”。\n\n"
        f"{context}\n\n问题：{question}"
    )
    resp = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return resp.choices[0].message.content, [chunks[i] for i in ids[0]]

if __name__ == "__main__":
    pdf = sys.argv[1] if len(sys.argv) > 1 else "test.pdf"
    index, chunks = build_index(pdf)
    while True:
        q = input("\n问题（q 退出）: ").strip()
        if q in ("q", "quit", ""):
            break
        ans, src = ask(index, chunks, q)
        print("\n回答:", ans)
        print("来源片段（节选）:", src[0][:80].replace("\n", " "), "...")
