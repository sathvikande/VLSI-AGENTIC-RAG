from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM

# 1. Load the database
# This connects to the chroma_db created by your ingest.py
vector_db = Chroma(persist_directory="./chroma_db", embedding_function=OllamaEmbeddings(model="nomic-embed-text"))

# 2. Setup the LLM
llm = OllamaLLM(model="llama3.1")

# 3. Direct Query Logic (No 'langchain.chains' needed)
question = input("Ask your VLSI question: ")

# Search for the most relevant document chunks
docs = vector_db.similarity_search(question, k=3)
context = "\n".join([doc.page_content for doc in docs])

# Send to LLM with the context
response = llm.invoke(f"Context: {context}\n\nQuestion: {question}")
print("\nAnswer:", response)
