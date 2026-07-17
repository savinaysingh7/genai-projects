from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import ConversationEntityMemory
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

# 🏷️ Entity Memory - Entities track karta hai
memory = ConversationEntityMemory(llm=llm)

memory.save_context(
    {"input": "My friend Josh is 30 years old"},
    {"output": "Nice to know about Josh!"}
)

print("--- Entity Memory ---")
print(memory.load_memory_variables({"input": "Tell me about Josh"}))
