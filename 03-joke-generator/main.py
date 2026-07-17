from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

topic = input("Enter topic: ")

model1 = ChatOpenAI(model="gpt-4.1-nano")
parser = StrOutputParser()

prompt1 = PromptTemplate(
    template="Generate 3 funny jokes about {topic}.",
    input_variables=["topic"]
)

chain1 = prompt1 | model1 | parser
jokes = chain1.invoke({"topic": topic})

print("\n--- Original Jokes ---")
print(jokes)

model2 = ChatAnthropic(model="claude-haiku-4-5")

prompt2 = PromptTemplate(
    template="You are a comedy expert. Analyze this joke: {jokes}. Create a funnier joke. Return old joke, new joke, analysis.",
    input_variables=["jokes"]
)

chain2 = prompt2 | model2 | parser
result = chain2.invoke({"jokes": jokes})

print("\n--- Analysis & Improved Jokes ---")
print(result)

print("\n--- Chain Graph ---")
chain2.get_graph().print_ascii()
