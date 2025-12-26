from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def extract_links(base_url, html):
    soup = BeautifulSoup(html, "lxml")
    links = set()

    base_domain = urlparse(base_url).netloc

    for a in soup.find_all("a", href=True):
        href = a["href"]
        full_url = urljoin(base_url, href)
        parsed = urlparse(full_url)

        if parsed.netloc != base_domain:
            continue

        # 🔥 Only documentation paths
        if "/documentation" in parsed.path:
            links.add(full_url)

    return links
