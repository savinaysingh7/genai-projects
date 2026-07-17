import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time
from langchain_community.document_loaders import WebBaseLoader

def is_lpu_url(url):
    """Check if URL belongs to LPU official website"""
    return "lpu" in urlparse(url).netloc.lower()

def get_links(url):
    """Fetch page and extract all links"""
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers, timeout=5)
        soup = BeautifulSoup(response.text, "html.parser")
        links = []
        for a in soup.find_all("a", href=True):
            link = urljoin(url, a["href"])
            links.append(link)
        return links
    except:
        return []

# Start URL
start_url = "https://www.lpu.in"
stack = [start_url]
visited = set()
pages = []
max_pages = 10

print("Starting LPU web crawler...")

while stack and len(pages) < max_pages:
    link = stack.pop()

    if link in visited:
        continue

    if not is_lpu_url(link):
        continue

    visited.add(link)
    print(f"Found [{len(pages)+1}/{max_pages}]: {link}")

    new_links = get_links(link)
    for new_link in new_links:
        if new_link not in visited and is_lpu_url(new_link):
            stack.append(new_link)

    pages.append(link)
    time.sleep(1)

print(f"\nTotal pages found: {len(pages)}")

# Load content using WebBaseLoader
print("\nLoading page content...")
loader = WebBaseLoader(pages)
docs = loader.load()

print(f"Total docs loaded: {len(docs)}")
print(f"\n--- Page 1 Content (first 500 chars) ---")
print(docs[0].page_content[:500])
