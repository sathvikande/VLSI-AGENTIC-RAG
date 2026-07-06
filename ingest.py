import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Configuration
data_dir = "./"
embeddings = OllamaEmbeddings(model="nomic-embed-text")
docs = []

# Load files, skipping the venv folder
for root, dirs, files in os.walk(data_dir):
    if "venv" in root: continue
    for file in files:
        path = os.path.join(root, file)
        try:
            if file.endswith('.pdf'):
                loader = PyPDFLoader(path)
                docs.extend(loader.load())
                print(f"Loaded: {file}")
            elif file.endswith('.sv') or file.endswith('.v'):
                docs.extend(TextLoader(path).load())
                print(f"Loaded: {file}")
        except Exception as e:
            print(f"Error loading {file}: {e}")

if docs:
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)
    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    print(f"Success! Indexed {len(chunks)} chunks.")
else:
    print("No documents found.")
