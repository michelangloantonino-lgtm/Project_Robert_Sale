md5_path="./md5.text"

#配置文件，配置出md5库的路径


#chroma
collections_name = "rag"
persist_directory = "./chroma_db"


#spliter

chunk_size=1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_char_number = 1000


similarity_threshold = 2

embedding_model_name = "qwen3-embedding:latest"
chat_model = "qwen3:4b"#每次检索返回匹配的数量

