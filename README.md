# AI 学习路线（光电信息科学与工程 · 大三）

从零开始补齐「Python + 大模型应用开发」能力的实践仓库，主线是 **AI 应用开发 + 光电专业背景**。

## 目录结构

```
AI学习路线/
├─ env_check.py              # 环境自检
├─ requirements.txt          # 依赖清单
├─ .env.example              # API Key 模板（复制为 .env 后填写，.env 不会提交）
├─ phase1_python/            # 阶段一：Python + API 基础
│   ├─ 01_weather.py         # 调天气 API（requests / JSON）
│   └─ 02_chat.py            # 多轮流式聊天机器人（openai SDK）
├─ phase2_rag/               # 阶段二：手写 RAG
│   ├─ mini_rag.py           # PDF→分块→向量化→FAISS检索→回答
│   └─ app.py                # Gradio 网页界面
└─ phase3_agent/             # 阶段三：Agent
    └─ mini_agent.py         # 手写工具调用循环（含光电公式工具）
```

## 环境准备

```powershell
pip install -r requirements.txt
python env_check.py          # 全部 [OK] 即可
```

API Key：把 `.env.example` 复制为 `.env`，填入智谱开放平台（bigmodel.cn）的 API Key。
智谱同时提供聊天模型和向量模型（embedding-3），适合本仓库的 RAG 示例。

## 运行方式

```powershell
# 阶段一
python phase1_python\01_weather.py
python phase1_python\02_chat.py

# 阶段二（准备一份 PDF 讲义）
cd phase2_rag
python mini_rag.py 你的讲义.pdf
python app.py 你的讲义.pdf     # 浏览器打开 http://127.0.0.1:7860

# 阶段三
python phase3_agent\mini_agent.py
```

## 学习进度

- [x] 环境搭建（Python / VS Code / Git / 依赖库）
- [ ] 阶段一：Python + API 基础（2026.10–12）
- [ ] 阶段二：Prompt + RAG → 项目一上线（2027.01–02）
- [ ] 阶段三：Agent + MCP + 简历初稿 + 投实习（2027.03）
- [ ] 阶段四：项目二（AI+光电）+ 3 篇技术博客（2027.04–05）
- [ ] 阶段五：暑期实习 + 秋招（2027.06–11）
