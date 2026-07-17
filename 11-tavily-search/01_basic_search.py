from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

# 🤖 LLM
llm = ChatOpenAI(model="gpt-4.1", temperature=0)

# 🔧 Create Tool
search_tool = TavilySearch(max_results=2)

# 🔗 Bind Tool
llm_with_tools = llm.bind_tools([search_tool])

# 📞 Tool Calling
response = llm_with_tools.invoke("Tell me the todays latest news about India")

print("--- Tool Calls ---")
print(response)

# ⚡ Tool Execution
tool_call = response.tool_calls[0]
result = search_tool.invoke(tool_call["args"])   #what is arg here ? - the arguments for the tool call

print("\n--- Search Results ---")
print(result)
