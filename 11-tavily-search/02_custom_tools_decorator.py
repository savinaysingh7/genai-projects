from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain_openai import ChatOpenAI

# =====================================================
# 1. BASIC @tool DECORATOR
# =====================================================

print("=" * 50)
print("1. BASIC @tool DECORATOR")
print("=" * 50)

@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

# Test the tool
result = add_numbers.invoke({"a": 5, "b": 3})
print(f"5 + 3 = {result}")

# =====================================================
# 2. @tool WITH STRING RETURN
# =====================================================

print("\n" + "=" * 50)
print("2. @tool WITH STRING RETURN")
print("=" * 50)

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a city."""
    # Simulated weather data
    weather_data = {
        "Delhi": "Sunny, 35°C",
        "Mumbai": "Rainy, 28°C",
        "Bangalore": "Cloudy, 24°C"
    }
    return weather_data.get(city, f"Weather data not available for {city}")

# Test the tool
result = get_weather.invoke({"city": "Delhi"})
print(f"Weather: {result}")

# =====================================================
# 3. @tool WITH MULTIPLE PARAMETERS
# =====================================================

print("\n" + "=" * 50)
print("3. @tool WITH MULTIPLE PARAMETERS")
print("=" * 50)

@tool
def calculate(expression: str, precision: int = 2) -> str:
    """Evaluate a mathematical expression with given precision."""
    try:
        result = eval(expression)
        return f"{result:.{precision}f}"
    except:
        return "Invalid expression"

# Test the tool
result = calculate.invoke({"expression": "3.14159 * 2", "precision": 3})
print(f"Result: {result}")

# =====================================================
# 4. @tool WITH LLM BINDING
# =====================================================

print("\n" + "=" * 50)
print("4. @tool WITH LLM BINDING")
print("=" * 50)

# Create LLM
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# Create tools
tools = [add_numbers, get_weather, calculate]

# Bind tools to LLM
llm_with_tools = llm.bind_tools(tools)

# Test tool calling
response = llm_with_tools.invoke("What is 15 + 25?")
print(f"Tool calls: {response.tool_calls}")

# Execute the tool
if response.tool_calls:
    tool_call = response.tool_calls[0]
    result = add_numbers.invoke(tool_call["args"])
    print(f"Result: {result}")

# =====================================================
# 5. @tool WITH TAVILY SEARCH
# =====================================================

print("\n" + "=" * 50)
print("5. @tool WITH TAVILY SEARCH")
print("=" * 50)

from langchain_tavily import TavilySearch

# Create Tavily tool
search_tool = TavilySearch(max_results=2)

@tool
def search_and_summarize(query: str) -> str:
    """Search the web and return a summary of results."""
    results = search_tool.invoke({"query": query})
    if "results" in results:
        summary = "\n".join([f"- {r['title']}" for r in results["results"]])
        return f"Found {len(results['results'])} results:\n{summary}"
    return "No results found"

# Test the tool
result = search_and_summarize.invoke({"query": "What is LangChain?"})
print(result)

# =====================================================
# 6. @tool WITH ERROR HANDLING
# =====================================================

print("\n" + "=" * 50)
print("6. @tool WITH ERROR HANDLING")
print("=" * 50)

@tool
def safe_divide(a: float, b: float) -> str:
    """Divide two numbers safely."""
    try:
        if b == 0:
            return "Error: Cannot divide by zero"
        result = a / b
        return f"{a} / {b} = {result:.2f}"
    except Exception as e:
        return f"Error: {str(e)}"

# Test the tool
result = safe_divide.invoke({"a": 10, "b": 3})
print(f"10 / 3 = {result}")

result = safe_divide.invoke({"a": 10, "b": 0})
print(f"10 / 0 = {result}")

# =====================================================
# 7. ALL TOOLS TOGETHER
# =====================================================

print("\n" + "=" * 50)
print("7. ALL TOOLS TOGETHER")
print("=" * 50)

# List all tools
print("Available tools:")
for t in [add_numbers, get_weather, calculate, search_and_summarize, safe_divide]:
    print(f"  - {t.name}: {t.description}")

# Bind all tools
all_tools = [add_numbers, get_weather, calculate, search_and_summarize, safe_divide]
llm_with_all_tools = llm.bind_tools(all_tools)

# Test with different queries
queries = [
    "What is 100 + 200?",
    "What is weather in Mumbai?",
    "Calculate 3.14 * 5",
]

for query in queries:
    print(f"\nQuery: {query}")
    response = llm_with_all_tools.invoke(query)
    if response.tool_calls:
        tool_call = response.tool_calls[0]
        print(f"Tool: {tool_call['name']}")
        print(f"Args: {tool_call['args']}")
