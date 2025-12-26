def normalize_title(title):
    title = title.lower()
    noise = ["overview", "introduction", "guide", "documentation"]
    for n in noise:
        title = title.replace(n, "")
    return title.strip().title()
