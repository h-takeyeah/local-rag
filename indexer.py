# Chroma requires sqlite3 >= 3.35.0 However Python 3.12.11 has sqlite3==3.34.1
__import__("pysqlite3")
import sys
sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_chroma.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface.embeddings import HuggingFaceEmbeddings


loader = PyPDFLoader("./rag_source_docs/syugyo-kisoku.pdf")
documents = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=128, separators=["\n\n", "\n", "。", "、", " ", ""])
texts = text_splitter.split_documents(documents)

# TODO: Investigate why I failed to use these models for embedding
# model_name = "Cohere/Cohere-embed-multilingual-v3.0"
# model_name = "pfnet/plamo-embedding-1b" # model_kwargs={"trust_remote_code":True}

model_name = "intfloat/multilingual-e5-large"
embedding_function = HuggingFaceEmbeddings(model_name=model_name)

Chroma.from_documents(documents=texts, embedding=embedding_function, persist_directory="./db")
