# Chroma requires sqlite3 >= 3.35.0 However Python 3.12.11 has sqlite3==3.34.1
__import__("pysqlite3")
import sys
sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import argparse
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain
from langchain_chroma.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface.embeddings import HuggingFaceEmbeddings
from langchain_ollama.llms import OllamaLLM

import indexer


parser = argparse.ArgumentParser()
parser.add_argument("--input", type=str, help="質問内容", required=True)
args = parser.parse_args()

embedding_function = HuggingFaceEmbeddings(model_name=indexer.model_name)
db = Chroma(persist_directory="./db", embedding_function=embedding_function)

retriever = db.as_retriever()

llm = OllamaLLM(model="llama3.2", base_url="http://192.168.5.2:11434")

prompt = ChatPromptTemplate.from_template(
    """以下の情報だけを使って、質問に簡潔に答えてください。

    {context}
    質問: {input}
    """)

document_chain = create_stuff_documents_chain(llm=llm, prompt=prompt)
retrieval_chain = create_retrieval_chain(retriever=retriever, combine_docs_chain=document_chain)

print("--- 質問 --")
print(args.input)
response = retrieval_chain.invoke({"input": args.input})

print("--- 回答 ---")
print(response["answer"])
print("--- bye ---")
