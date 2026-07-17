from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path=".",
    glob="*.pdf",
    loader_cls=PyPDFLoader,
    show_progress=True
)

docs = list(loader.lazy_load())

print(f"Total pages loaded: {len(docs)}")
print(f"\n--- Page 1 (first 500 chars) ---")
print(docs[0].page_content[:500])
