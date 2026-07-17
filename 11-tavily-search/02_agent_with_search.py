from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

# 🤖 LLM
llm = ChatOpenAI(model="gpt-4.1", temperature=0)

# 🔧 Tools
search_tool = TavilySearch(max_results=3)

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
result = executor.invoke({"input": "What are the latest AI news?"})
print(result["output"])
