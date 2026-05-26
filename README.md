# RAG 智能客服

一个基于 `Streamlit + LangChain + Chroma` 搭建的轻量级本地 RAG 智能客服项目。

项目支持：

- 上传本地 `txt` 文档构建知识库
- 使用向量检索进行知识增强问答
- 保留多轮对话历史
- 将向量库和聊天记录持久化到本地

适合作为 RAG 入门练习、课程作业演示，或者后续二次开发的基础原型。

## 项目预览

- 知识库上传页面：上传文本文件并写入 Chroma 向量库
- 智能问答页面：基于知识库内容进行多轮问答



## 技术栈

- Python 3
- Streamlit
- LangChain
- Chroma
- DashScope Embeddings
- Tongyi / Qwen 聊天模型

## 项目结构

```text
RAG智能客服/
├─ app_file_upload.py      # 知识库上传页面
├─ app_qa.py               # 智能问答页面
├─ rag.py                  # RAG 主流程
├─ knowledge_base.py       # 文本切分、去重、向量入库
├─ vector_stores.py        # 向量检索器封装
├─ file_history_store.py   # 本地对话历史存储
├─ config_data.py          # 项目配置
├─ data/                   # 示例知识库文本
├─ chroma_db/              # 本地向量库数据（运行后生成）
├─ chat_history/           # 本地聊天记录（运行后生成）
└─ requirements.txt        # Python 依赖
```

## 功能说明

### 1. 知识库导入

运行上传页面后，可以上传 `txt` 文件。

项目会自动完成：

- 文本读取
- MD5 去重
- 长文本切分
- 向量化并写入 Chroma

### 2. RAG 问答

问答页面会在用户提问后执行以下流程：

1. 根据问题到本地向量库中检索相关片段
2. 将检索结果和历史消息一起拼接到提示词中
3. 调用大模型生成回答
4. 将当前会话写入本地历史文件

## 环境准备

### 1. 创建虚拟环境

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

本项目默认使用阿里云 DashScope 相关模型，请先配置环境变量：

```bash
DASHSCOPE_API_KEY=your_api_key
```

Windows PowerShell:

```powershell
$env:DASHSCOPE_API_KEY="your_api_key"
```

如果你希望长期生效，建议写入系统环境变量或自行补充 `.env` 加载方案。

## 启动方式

### 1. 启动知识库上传页面

```bash
streamlit run app_file_upload.py
```

### 2. 启动问答页面

```bash
streamlit run app_qa.py
```

## 使用示例

仓库中的 `data/` 目录提供了示例文本：

- `尺码推荐.txt`
- `洗涤养护.txt`
- `颜色选择.txt`

你可以先运行上传页面，把这些内容导入知识库，再打开问答页面进行提问，例如：

- `针织毛衣如何保养？`
- `不同肤色适合什么颜色？`
- `尺码偏小还是偏大？`

## 核心配置

主要配置位于 `config_data.py`：

- `chunk_size`：文本切分长度
- `chunk_overlap`：切分重叠长度
- `separators`：中文优先的切分符
- `collection_name`：Chroma 集合名称
- `embedding_model_name`：Embedding 模型
- `chat_model_name`：对话模型

## 当前限制

这个项目当前更偏向原型验证，适合学习和演示，暂未覆盖完整生产能力，例如：

- 仅支持上传 `txt` 文件
- 会话 `session_id` 目前是固定值
- 缺少单元测试和自动化部署配置
- `requirements.txt` 仍然偏大，后续可进一步精简
- 缺少更细粒度的异常处理和权限控制

## 后续可优化方向

- 支持 `pdf / docx / markdown` 等更多文档格式
- 增加多用户会话隔离
- 增加来源引用和命中片段展示
- 提供 `.env` 配置与更规范的设置管理
- 补充测试、日志和部署脚本
- 将上传页和问答页整合为统一应用

## 适用场景

- RAG 学习项目
- 智能客服原型
- 企业知识库问答 Demo
- 课程设计 / 毕业设计展示

## License

当前仓库未声明许可证。如果你准备公开发布到 GitHub，建议补充 `LICENSE` 文件，例如 `MIT`。
