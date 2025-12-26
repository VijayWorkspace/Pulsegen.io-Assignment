from crawler.fetcher import fetch_html
from crawler.link_parser import extract_links
from processor.content_cleaner import clean_content
from processor.section_parser import parse_sections
from generator.module_generator import generate_modules
import argparse, json

visited = set()

def crawl(url, depth=0, max_depth=2):
    # Always return a list
    if url in visited or depth > max_depth or len(visited) > 50:
        return []

    visited.add(url)

    html = fetch_html(url)
    if not html:
        return []

    content = clean_content(html)
    sections = parse_sections(content)

    links = extract_links(url, html)
    for link in links:
        child_sections = crawl(link, depth + 1, max_depth)
        if child_sections:
            sections.extend(child_sections)

    return sections



if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--urls", nargs="+", required=True)
    args = parser.parse_args()

    all_sections = []
    for url in args.urls:
        all_sections.extend(crawl(url))

    result = generate_modules(all_sections)

    with open("output/sample_output.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"[DEBUG] Total sections extracted: {len(all_sections)}")


    print("✅ Extraction completed with structured output")
