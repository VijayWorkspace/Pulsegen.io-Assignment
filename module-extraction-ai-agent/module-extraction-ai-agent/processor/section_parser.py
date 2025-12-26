def parse_sections(cleaned_content):
    sections = []
    current = None

    for tag, text in cleaned_content:
        if tag in ("h1", "h2"):
            if current:
                sections.append(current)
            current = {
                "title": text,
                "content": [],
                "subsections": []
            }

        elif tag == "h3" and current:
            current["subsections"].append({
                "title": text,
                "content": []
            })

        elif tag in ("p", "li") and current:
            if current["subsections"]:
                current["subsections"][-1]["content"].append(text)
            else:
                current["content"].append(text)

    if current:
        sections.append(current)

    return sections
