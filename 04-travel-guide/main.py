from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

city = input("Enter city name: ")

model1 = ChatOpenAI(model="gpt-4.1-nano")
model2 = ChatAnthropic(model="claude-haiku-4-5")
model3 = ChatOpenAI(model="gpt-4o-mini")

parser = StrOutputParser()

prompt1 = PromptTemplate(template="You are a travel expert. Top 5 tourist attractions in {city}.", input_variables=["city"])
prompt2 = PromptTemplate(template="You are a food expert. Best food options in {city}.", input_variables=["city"])
prompt3 = PromptTemplate(template="You are a weather expert. Best time to visit {city}.", input_variables=["city"])

parallel_chain = RunnableParallel(
    attractions=prompt1 | model1 | parser,
    food=prompt2 | model2 | parser,
    best_time=prompt3 | model3 | parser
)

result = parallel_chain.invoke({"city": city})

print("\n--- Tourist Attractions ---")
print(result["attractions"])
print("\n--- Food Options ---")
print(result["food"])
print("\n--- Best Time to Visit ---")
print(result["best_time"])

print("\n--- Chain Graph ---")
parallel_chain.get_graph().print_ascii()
