# md5
md5_path = "./md5.text"

# chroma
collection_name = "rag"
persist_directory = "./chroma_db"

# spliter
chunk_size = 1000
chunk_overlap = 100
separators = [
    "\n\n",    # 段落分隔
    "\n",      # 换行分隔
    "。",      # 句号
    "！",      # 感叹号
    "？",      # 问号
    "；",      # 分号
    "，",      # 逗号
    " ",       # 空格
    ""         # 字符级
]
max_split_char_number = 1000

# retriever
similarity_threshold = 2

# model
embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"


session_config = {
        "configurable": {
            "session_id": "user_001",
        }
    }