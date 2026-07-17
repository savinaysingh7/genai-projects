import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import time

valid_web_links = []
valid_pdf_links = []
que = []

def is_valid_link(url):
    """Check if URL is valid (belongs to LPU)"""
    return "lpu" in urlparse(url).netloc.lower()

def classify_link(url):
    """Classify link as web or pdf"""
    if url.endswith(".pdf"):
        valid_pdf_links.append(url)
    else:
        valid_web_links.append(url)

def parse_webpage(url):
    """Parse webpage and extract all links"""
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

# Start from homepage
start_url = "https://www.lpu.in"
que.append(start_url)
visited = set()
max_pages = 10

print("Starting LPU web crawler...\n")

while que and len(valid_web_links) + len(valid_pdf_links) < max_pages:
    link = que.pop(0)

    if link in visited:
        continue

    if not is_valid_link(link):
        continue

    visited.add(link)
    print(f"Processing: {link}")

    # Parse webpage and get links
    links = parse_webpage(link)

    # Classify and push valid links
    for new_link in links:
        if new_link not in visited and is_valid_link(new_link):
            classify_link(new_link)
            que.append(new_link)

    time.sleep(1)

print(f"\n--- Results ---")
print(f"Valid web links: {len(valid_web_links)}")
print(f"Valid PDF links: {len(valid_pdf_links)}")

print("\nWeb Links:")
for i, link in enumerate(valid_web_links[:10], 1):
    print(f"{i}. {link}")

print("\nPDF Links:")
for i, link in enumerate(valid_pdf_links[:10], 1):
    print(f"{i}. {link}")
