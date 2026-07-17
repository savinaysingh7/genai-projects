from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import VectorStoreRetrieverMemory
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

# 📦 Vector Store Memory - Semantic search possible
embeddings = OpenAIEmbeddings()

# Initial texts with some content
initial_texts = ["Python is a programming language", "Java is also popular"]
vectorstore = FAISS.from_texts(initial_texts, embeddings)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
memory = VectorStoreRetrieverMemory(retriever=retriever)

memory.save_context(
    {"input": "I love Python programming"},
    {"output": "Python is great for programming!"}
)

memory.save_context(
    {"input": "Machine learning is fascinating"},
    {"output": "ML is a subset of AI."}
)

print("--- Vector Store Memory ---")
print(memory.load_memory_variables({"prompt": "Tell me about programming"}))
