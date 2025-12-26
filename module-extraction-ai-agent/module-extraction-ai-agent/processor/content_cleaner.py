from bs4 import BeautifulSoup

def clean_content(html):
    soup = BeautifulSoup(html, "lxml")

    for tag in soup(["nav", "footer", "header", "script", "style"]):
        tag.decompose()

    content = []
    for tag in soup.find_all(["h1", "h2", "h3", "p", "li"]):
        text = tag.get_text(strip=True)
        if len(text) > 40:
            content.append((tag.name, text))

    return content
