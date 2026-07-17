from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

@tool
def add_numbers(a: int, b: int) -> int:
    """Adds two numbers."""
    return a + b

@tool
def weather_jalandhar() -> str:
    """Returns the current temperature in Jalandhar."""
    return "The current temperature in Jalandhar is 36°C."

llm = ChatOpenAI(model="gpt-4o", temperature=0)   # Use a valid OpenAI model

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

tools = [add_numbers, weather_jalandhar]
agent = create_tool_calling_agent(llm=llm, tools=tools, prompt=prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# 👇 Ask for three numbers
response = agent_executor.invoke({"input": "Add 25, 35 and 45."})
print("Final Output:", response["output"])