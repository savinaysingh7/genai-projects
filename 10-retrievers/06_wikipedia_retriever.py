import wikipedia
from langchain_community.retrievers import WikipediaRetriever

# Wikipedia API requires User-Agent
wikipedia.set_user_agent("MyApp/1.0 (myemail@example.com)")

# Initialize retriever
retriever = WikipediaRetriever(top_k_results=2, lang="en")

# Query
query = "Python programming language"

# Get results
docs = retriever.invoke(query)

print("--- Wikipedia Results ---")
for i, doc in enumerate(docs, 1):
    print(f"\n--- Result {i} ---")
    print(f"Content:\n{doc.page_content[:500]}...")
