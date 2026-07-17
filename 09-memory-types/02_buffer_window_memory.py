from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import ConversationBufferWindowMemory

# 🪟 Buffer Window Memory - Sirf last k messages
memory = ConversationBufferWindowMemory(k=3)

memory.save_context({"input": "Message 1"}, {"output": "Response 1"})
memory.save_context({"input": "Message 2"}, {"output": "Response 2"})
memory.save_context({"input": "Message 3"}, {"output": "Response 3"})
memory.save_context({"input": "Message 4"}, {"output": "Response 4"})  # Message 1 bhool jaayega

print("--- Buffer Window Memory (k=3) ---")
print(memory.load_memory_variables({}))
