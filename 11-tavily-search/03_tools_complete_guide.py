from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain_core.messages import ToolMessage
from langchain_core.prompts import ChatPromptTemplate
from langgraph.prebuilt import create_react_agent

# =====================================================
# PART 1: TAVILY SEARCH TOOL
# =====================================================

print("=" * 50)
print("PART 1: Tavily Search Tool")
print("=" * 50)

# 🤖 LLM
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# 🔧 Create Tool
search_tool = TavilySearch(max_results=2)

# 🔗 Bind Tool
llm_with_tools = llm.bind_tools([search_tool])

# 📞 Tool Calling
response = llm_with_tools.invoke("Tell me the todays latest news")
print("\nTool Calls:")
print(response.tool_calls)

# ⚡ Tool Execution
tool_call = response.tool_calls[0]
result = search_tool.invoke(tool_call["args"])
print("\nSearch Result:")
print(result)

# =====================================================
# PART 2: CUSTOM TOOL CREATION
# =====================================================

print("\n" + "=" * 50)
print("PART 2: Custom Tool Creation")
print("=" * 50)

# 🛠️ Create Custom Tool
@tool
def character_count(text: str) -> int:
    """Returns the number of characters in the given text."""
    return len(text)

# 🔗 Bind Tool
llm_with_tools = llm.bind_tools([character_count])

# 📞 Tool Calling
query = "Count the characters in 'LangChain'."
response = llm_with_tools.invoke(query)
print("\nTool Calls:")
print(response.tool_calls)

# ⚡ Tool Execution
tool_call = response.tool_calls[0]
result = character_count.invoke(tool_call["args"])
print("\nTool Result:")
print(result)

# 📤 Send Tool Result Back
tool_message = ToolMessage(
    content=str(result),
    tool_call_id=tool_call["id"],
)

final_response = llm_with_tools.invoke([
    query,
    response,
    tool_message,
])
print("\nFinal Answer:")
print(final_response.content)

# =====================================================
# PART 3: AGENT WITH TOOLS
# =====================================================

print("\n" + "=" * 50)
print("PART 3: Agent with Tools")
print("=" * 50)

# 📝 Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 🔗 Create Agent
agent = create_react_agent(llm, [character_count])

# ▶️ Run
response = agent.invoke({"messages": [("user", "Count the characters in 'LangChain' and multiply the result by 3.")]})

print("\nAgent Output:")
print(response["messages"][-1].content)
