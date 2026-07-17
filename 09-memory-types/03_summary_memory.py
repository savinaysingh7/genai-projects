from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import ConversationSummaryMemory
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

# 📝 Summary Memory - Conversation ka summary store
memory = ConversationSummaryMemory(llm=llm)

memory.save_context(
    {"input": "I'm learning Python"},
    {"output": "Great! Python is a versatile language."}
)

memory.save_context(
    {"input": "I want to learn machine learning"},
    {"output": "ML is a great next step after Python!"}
)

print("--- Summary Memory ---")
print(memory.load_memory_variables({}))
