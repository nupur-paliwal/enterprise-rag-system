import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data"
DB_PATH = BASE_DIR / "vectorstore"

def ingest_documents():
    documents = []

    for file in os.listdir(DATA_PATH):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(str(DATA_PATH / file))
            documents.extend(loader.load())

    if not documents:
        print("❌ No documents found inside data folder.")
        return

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    embeddings = OllamaEmbeddings(model="nomic-embed-text")

    vectorstore = FAISS.from_documents(chunks, embeddings)

    DB_PATH.mkdir(exist_ok=True)

    vectorstore.save_local(str(DB_PATH))

    print("✅ Vector store created successfully!")

if __name__ == "__main__":
    ingest_documents()
