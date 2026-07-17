import os
import webbrowser
from dotenv import load_dotenv
load_dotenv()

from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor

# -----------------------------
# App Paths
# -----------------------------
VS_CODE_PATH = r"C:\Users\savin\AppData\Local\Programs\Microsoft VS Code\Code.exe"
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
FIREFOX_PATH = r"C:\Program Files\Mozilla Firefox\firefox.exe"
YOUTUBE_MUSIC = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# -----------------------------
# Tool: App Opener
# -----------------------------
@tool
def app_opener(text: str) -> str:
    """Open applications based on user command. 
    Examples: 'open vs code', 'open chrome', 'play music', 'open firefox'"""
    text = text.lower()
    
    if "vs code" in text or "vscode" in text or "code" in text:
        os.startfile(VS_CODE_PATH)
        return "✅ VS Code opened successfully!"
    
    elif "chrome" in text:
        os.startfile(CHROME_PATH)
        return "✅ Chrome opened successfully!"
    
    elif "firefox" in text:
        os.startfile(FIREFOX_PATH)
        return "✅ Firefox opened successfully!"
    
    elif "music" in text or "play" in text:
        webbrowser.open(YOUTUBE_MUSIC)
        return "✅ Playing music on YouTube!"
    
    else:
        return f"❌ Cannot open: {text}"

# -----------------------------
# Create LLM
# -----------------------------
llm = ChatOpenAI(model="gpt-4.1-nano", temperature=0)

# -----------------------------
# Create Prompt
# -----------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a mini Jarvis assistant. 
    When user says to open something, use the app_opener tool.
    Always use the tool to open apps."""),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}")
])

# -----------------------------
# Create Agent
# -----------------------------
tools = [app_opener]

agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# -----------------------------
# Create Agent Executor
# -----------------------------
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# -----------------------------
# Interactive Loop
# -----------------------------
print("🤖 Mini Jarvis - Voice Assistant")
print("Type 'quit' to exit\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "quit":
        print("👋 Goodbye!")
        break
    
    response = agent_executor.invoke({"input": user_input})
    print(f"Jarvis: {response['output']}\n")
