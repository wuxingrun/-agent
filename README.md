# 🤖 智扫通：基于 RAG 与 ReAct 智能体的扫地机器人智能客服系统

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/Framework-LangChain-green.svg)](https://www.langchain.com/)

## 🌟 项目简介
本项目是一款专为扫地机器人设计的智能客服系统。它不仅能通过 **RAG (检索增强生成)** 技术回答用户关于产品使用、维护和故障排除的专业问题，还能通过 **ReAct 智能体架构** 自主规划任务，为用户生成个性化的年度使用报告。

---

## 🚀 核心技术亮点

### 1. 🧠 高级 Agent 决策架构 (ReAct)
项目采用了 **ReAct (Reasoning and Acting)** 模式，使智能体能够根据用户意图自主选择工具：
- **工具集成**：集成了天气查询、用户定位、外部 CSV 数据检索等多种工具。
- **动态 Prompt 切换**：通过自定义中间件监控工具调用状态，当触发“报告生成”逻辑时，系统会自动从“客服模式”切换到“专业报告写手模式”。

### 2. 📚 闭环 RAG 知识库系统
- **向量数据库**：使用 **Chroma** 作为底层存储，实现毫秒级的语义检索。
- **自动化入库流**：支持 PDF/TXT 格式，内置 **MD5 去重机制**，确保知识库的高效更新与准确性。
- **精准总结**：结合 LangChain 的 LCEL 表达式，实现“检索-过滤-总结”的完整闭环。

### 3. 📊 结构化数据分析
- 能够解析外部 `records.csv` 使用记录，结合大模型能力，将枯燥的运行数据转化为易读的 Markdown 格式用户报告。

---

## 🛠️ 技术栈
- **大模型**: 通义千问 (Qwen-Max)
- **框架**: LangChain, LangGraph
- **前端**: Streamlit
- **向量库**: ChromaDB
- **数据处理**: Pandas, PyPDF2

---

## 📂 项目结构
```text
├── agent/                # Agent 核心逻辑与工具定义
│   ├── tools/            # 自定义工具集与中间件
│   └── react_agent.py    # ReAct 智能体实现
├── rag/                  # RAG 服务与向量库管理
├── data/                 # 原始知识库文件 (PDF/TXT) 与外部数据 (CSV)
├── config/               # 配置文件 (YAML)
├── prompts/              # 动态提示词模板
└── app.py                # Streamlit 前端入口
```

---

## 🏁 快速开始

### 1. 环境准备
```bash
pip install -r requirements.txt
```

### 2. 配置 API Key
在 `config/rag.yml` 中配置你的模型参数，并确保环境变量中已设置 `DASHSCOPE_API_KEY`。

### 3. 启动应用
```bash
streamlit run app.py
```

---

## 💡 个人收获
通过本项目，我深入掌握了：
1. 如何构建具备**多步推理能力**的 Agent 智能体。
2. 如何优化 RAG 系统的**检索精度**与**响应速度**。
3. 如何利用**中间件机制**实现复杂的 Prompt 动态管理。