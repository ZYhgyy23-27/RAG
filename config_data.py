import os

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
md5_path = os.path.join(_BASE_DIR, "md5.txt")

#Chroma（与 config 同目录，与 knowledge_base 上传写入的是同一库）
collection_name = "rag"
persist_directory = os.path.join(_BASE_DIR, "chroma_db")

#spliter
chunk_size = 1000
chunk_overlap = 100
separator = ["\n\n","\n","。","？","！","，",",",""]
max_split_char_number=1000  #文本分割的阈值


# 检索 top-k（过小易被无关分块占满）
retriever_k = 1
similarity_threshold = retriever_k  # 兼容旧名

embedding_model_name = "text-embedding-v4"
chat_model_name = "qwen3-max"

#
session_config = {
    "configurable": {
        "session_id": "user_001"
    }
}