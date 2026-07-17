from dotenv import load_dotenv
load_dotenv()

from langchain_community.tools import TavilySearchResults

# 🔧 Create Tavily tool
search_tool = TavilySearchResults(max_results=3)

# 🔎 Use tool
results = search_tool.invoke("What is machine learning?")

print("--- LangChain Tavily Tool Results ---")
for i, result in enumerate(results, 1):
    print(f"\n--- Result {i} ---")
    print(f"Title: {result['title']}")
    print(f"URL: {result['url']}")
    print(f"Content: {result['content'][:200]}...")
