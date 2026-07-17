from dotenv import load_dotenv
load_dotenv()

from langchain_community.memory.kg import ConversationKGMemory
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

# 🕸️ Knowledge Graph Memory - Relationships track karta hai
memory = ConversationKGMemory(llm=llm)

memory.save_context(
    {"input": "Josh works at Google"},
    {"output": "That's great!"}
)

print("--- Knowledge Graph Memory ---")
print(memory.load_memory_variables({"input": "Where does Josh work?"}))
