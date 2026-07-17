from dotenv import load_dotenv
load_dotenv()

from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import OpenAIEmbeddings

url = "https://www.flipkart.com/apple-macbook-neo-a18-pro-2026-pro-8-gb-256-gb-ssd-tahoe-mhff4hn-a/p/itm8c46a289d349a?pid=COMHH8C5GRDQYNCY&lid=LSTCOMHH8C5GRDQYNCYMNIDDD&marketplace=FLIPKART&q=macbook&store=6bo%2Fb5g&srno=s_1_1&otracker=search&otracker1=search&fm=organic&iid=2e459ae4-c7bc-4c0f-828a-a4962019f34a.COMHH8C5GRDQYNCY.SEARCH&ppt=None&ppn=None&ssid=0lc466br9ttrfzeo1783665042140&qH=864faee128623e2f&ov_redirect=true"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# Load web page
loader = WebBaseLoader(url, header_template=headers)
docs = loader.load()

print(f"Total pages loaded: {len(docs)}")
print(f"\n--- Page Content (first 500 chars) ---")
print(docs[0].page_content[:500])

# Create embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
doc_vectors = embeddings.embed_documents([docs[0].page_content])

print(f"\n--- Embeddings ---")
print(f"Vector dimensions: {len(doc_vectors[0])}")
