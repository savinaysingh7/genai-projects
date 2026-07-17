from dotenv import load_dotenv
load_dotenv()

from langchain_classic.memory import ConversationSummaryBufferMemory
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")

# 📝📊 Summary Buffer Memory - Summary + Recent messages
memory = ConversationSummaryBufferMemory(
    llm=llm,
    max_token_limit=100
)

memory.save_context(
    {"input": "My name is Savinay"},
    {"output": "Hello Savinay!"}
)

memory.save_context(
    {"input": "I'm learning Python"},
    {"output": "Great! Python is versatile."}
)

memory.save_context(
    {"input": "Now I want to learn ML"},
    {"output": "ML is a great next step!"}
)

print("--- Summary Buffer Memory ---")
print(memory.load_memory_variables({}))
