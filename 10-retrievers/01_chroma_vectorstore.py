from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

# Create documents
doc1 = Document(
    page_content="Albert Einstein was a theoretical physicist known for developing the theory of relativity.",
    metadata={"field": "Physics", "country": "Germany"}
)

doc2 = Document(
    page_content="Mahatma Gandhi was a leader of India's non-violent independence movement against British rule.",
    metadata={"field": "Politics", "country": "India"}
)

doc3 = Document(
    page_content="Marie Curie was a pioneering scientist who conducted groundbreaking research on radioactivity.",
    metadata={"field": "Chemistry", "country": "Poland"}
)

doc4 = Document(
    page_content="Leonardo da Vinci was a Renaissance artist and inventor, best known for the Mona Lisa.",
    metadata={"field": "Art", "country": "Italy"}
)

doc5 = Document(
    page_content="Martin Luther King Jr. was an American civil rights leader who advocated for equality.",
    metadata={"field": "Civil Rights", "country": "USA"}
)

docs = [doc1, doc2, doc3, doc4, doc5]

# Create vector store
vector_store = Chroma.from_documents(
    documents=docs,
    embedding=OpenAIEmbeddings(),
    collection_name="sample"
)

# Add documents
vector_store.add_documents(docs)

# View documents
print("--- All Documents ---")
print(vector_store.get(include=['documents', 'metadatas']))

# Search
print("\n--- Similarity Search ---")
results = vector_store.similarity_search(query="Who is a physicist?", k=2)
for doc in results:
    print(doc.page_content)

# Search with score
print("\n--- Search with Score ---")
results = vector_store.similarity_search_with_score(query="Who is a physicist?", k=2)
for doc, score in results:
    print(f"Score: {score} | {doc.page_content}")

# Metadata filtering
print("\n--- Metadata Filter (India) ---")
results = vector_store.similarity_search(query="", filter={"country": "India"})
for doc in results:
    print(doc.page_content)

# Update document
updated_doc = Document(
    page_content="Albert Einstein revolutionized modern physics with his contributions to quantum mechanics.",
    metadata={"field": "Physics", "country": "Germany"}
)
print("\n--- Updated Document ---")
vector_store.update_document(document_id="some_id", document=updated_doc)

# Delete document
vector_store.delete(ids=["some_id"])
print("\n--- Document Deleted ---")
