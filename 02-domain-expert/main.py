from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser

st.header("Domain Expert Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

for msg in st.session_state.history:
    if isinstance(msg, HumanMessage):
        st.write(f"**You:** {msg.content}")
    else:
        st.write(f"**Bot:** {msg.content}")

domain = st.selectbox("Select a domain", [
    "Health Care",
    "Technology",
    "Finance",
    "Education",
    "Legal"
])

user_input = st.text_input("Enter your question:")

if st.button("Submit") and user_input:
    model = ChatAnthropic(model="claude-haiku-4-5")

    chat_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful {domain} expert."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "Tell me something about the {topic}")
    ])

    chain = chat_prompt | model | StrOutputParser()

    with st.spinner("Thinking..."):
        result = chain.invoke({"domain": domain, "topic": user_input, "history": st.session_state.history})

    st.session_state.history.append(HumanMessage(content=user_input))
    st.session_state.history.append(AIMessage(content=result))

    st.write(result)
