from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_community.tools import TavilySearchResults
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

# 🔧 Create tools
search_tool = TavilySearchResults(max_results=3)

# 🤖 LLM
llm = ChatOpenAI(model="gpt-4o")

# 📝 Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Use search tool when needed."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# 🔗 Create agent
agent = create_tool_calling_agent(llm, [search_tool], prompt)

# ⚡ Create executor
executor = AgentExecutor(agent=agent, tools=[search_tool], verbose=True)

# ▶️ Run
result = executor.invoke({"input": "What are the latest trends in AI?"})
print(result["output"])
