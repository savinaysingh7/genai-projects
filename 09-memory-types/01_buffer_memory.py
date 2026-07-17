from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import ConversationBufferMemory

# 💾 Buffer Memory - Saari conversation store
memory = ConversationBufferMemory()

# Context save karo
memory.save_context(
    {"input": "My name is Savinay"},
    {"output": "Hello Savinay! Nice to meet you."}
)

memory.save_context(
    {"input": "I am learning Python"},
    {"output": "Great! Python is a versatile language."}
)

# History load karo
print("--- Buffer Memory ---")
print(memory.load_memory_variables({}))
