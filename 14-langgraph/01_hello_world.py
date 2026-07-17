from langgraph.graph import StateGraph, START, END

# 📦 Node function — dictionary use karke
def helloworld(state: dict) -> dict:
    state["msg"] = "helloworld"
    return state

# 🔄 Graph banao
graph = StateGraph(dict)

# 📦 Node add karo
graph.add_node("hello", helloworld)

# 🔗 Edges add karo
graph.add_edge(START, "hello")
graph.add_edge("hello", END)

# 🔨 Compile karo
app = graph.compile()

# ▶️ Run karo
result = app.invoke({})
print(result)
