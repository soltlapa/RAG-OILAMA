# RAG - 基于Ollama的本地化检索增强生成系统

## 项目简介

这是一个完全本地化的RAG（检索增强生成）系统，使用Ollama运行本地大语言模型，无需API密钥，数据完全在本地处理。

## 功能特点

- **完全本地化**：使用Ollama本地模型，无需联网
- **隐私保护**：所有数据都在本地处理，不会上传到任何服务器
- **零成本**：无API调用费用
- **易于使用**：直接运行Python脚本

## 环境要求

- Python 3.11+
- Ollama（本地运行）
- 8GB RAM（推荐16GB）

## 快速开始

### 1. 安装Ollama

```bash
# Windows/macOS
# 从官网下载安装包：https://ollama.com/download

# Linux
curl -fsSL https://ollama.com/install.sh | sh

# 启动Ollama服务
ollama serve
```

### 2. 下载Ollama模型

```bash
# 下载embedding模型
ollama pull nomic-embed-text

# 下载LLM模型
ollama pull qwen2.5:3b
```

### 3. 安装项目依赖

```bash
# 进入项目目录
cd RAG-OILAMA

# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# 安装依赖
pip install -e .
```

### 4. 运行项目

```bash
python main.py
```

## 使用方法

1. **准备文档**：将你的文档放在项目目录下，支持Markdown格式
2. **修改文档路径**：在`main.py`中修改`doc_file`参数指向你的文档
3. **运行程序**：执行`python main.py`
4. **输入问题**：在命令行中输入关于文档的问题

## 项目结构

```
RAG-OILAMA/
├── main.py                          # 主程序入口
├── doc.md                           # 测试文档
├── pyproject.toml                   # 项目配置和依赖
├── README.md                        # 项目说明
├── .gitignore                       # Git忽略配置
├── .python-version                  # Python版本配置
├── mmarco-mMiniLMv2-L12-H384-v1/   # 重排序模型（CrossEncoder）
└── src/
    └── rag/
        ├── __init__.py              # 模块导出
        ├── document_processor.py    # 文档处理模块
        ├── embedding_service.py     # 向量化服务模块
        ├── vector_store.py          # 向量存储与检索模块
        ├── reranker.py              # 重排序模块
        └── llm_service.py           # LLM生成模块
```

## 模块说明

### document_processor.py - 文档处理模块
- **功能**：读取文档并按段落分块
- **核心函数**：`split_into_chunks(doc_file: str) -> List[str]`
- **分块策略**：按双换行符`\n\n`分割，每个段落作为一个文本块

### embedding_service.py - 向量化服务模块
- **功能**：将文本转换为向量表示
- **核心函数**：`embed_chunk(chunk: str) -> List[float]`
- **技术**：调用Ollama的nomic-embed-text模型，生成768维向量
- **作用**：让计算机能够计算文本之间的语义相似度

### vector_store.py - 向量存储与检索模块
- **功能**：存储向量并执行相似度检索
- **核心函数**：
  - `save_embeddings(chunks, embeddings)` - 保存文档向量到ChromaDB
  - `retrieve(query_embedding, top_k)` - 根据查询向量检索最相似的文档块
- **技术**：使用ChromaDB向量数据库，基于余弦相似度进行检索

### reranker.py - 重排序模块
- **功能**：对检索结果进行精排序
- **核心函数**：`rerank(query, retrieved_chunks, top_k) -> List[str]`
- **技术**：使用CrossEncoder（交叉编码器）对查询和文档对进行精细评分
- **作用**：提升检索精度，确保最相关的内容排在前面

### llm_service.py - LLM生成模块
- **功能**：基于检索结果生成自然语言回答
- **核心函数**：`generate(query, chunks) -> str`
- **技术**：调用Ollama的qwen2.5:3b模型，结合上下文生成回答
- **特点**：如果文档中有相关内容则基于文档回答，否则使用模型自身知识回答

## 工作流程

```
用户输入问题
    ↓
embedding_service: 问题转向量
    ↓
vector_store: 向量检索，找到相关文档块
    ↓
reranker: 精排序，精选最相关的块
    ↓
llm_service: 基于检索结果生成回答
    ↓
返回答案
```

## 技术栈

- **Embedding模型**：Ollama nomic-embed-text（768维）
- **LLM模型**：Ollama qwen2.5:3b
- **向量数据库**：ChromaDB
- **重排序模型**：mmarco-mMiniLMv2-L12-H384-v1（本地CrossEncoder）

