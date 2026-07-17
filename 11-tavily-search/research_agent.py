from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent

# 1️⃣ Define the Tool
search_tool = TavilySearch(max_results=3)

@tool
def web_search(query: str) -> str:
    """Search the web for real-time information."""
    results = search_tool.invoke({"query": query})
    if "results" in results:
        return "\n".join([f"- {r['title']}: {r['content']}" for r in results["results"]])
    return "No results found."

# 2️⃣ Create the Agent
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)
tools = [web_search]
agent = create_react_agent(llm, tools)

# 3️⃣ Run it
print("🤖 Research Agent: Ask me anything! (Type 'quit' to exit)")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    
    response = agent.invoke({"messages": [("user", user_input)]})
    print(f"Agent: {response['messages'][-1].content}\n")
