def build_hierarchy(cleaned_content):
    hierarchy = {}
    current_module = None

    for tag, text in cleaned_content:
        if tag == "h1" or tag == "h2":
            current_module = text
            hierarchy[current_module] = {
                "description": "",
                "submodules": {}
            }

        elif tag == "h3" and current_module:
            hierarchy[current_module]["submodules"][text] = ""

        elif tag == "p" and current_module:
            if hierarchy[current_module]["description"] == "":
                hierarchy[current_module]["description"] = text
            else:
                if hierarchy[current_module]["submodules"]:
                    last_sub = list(hierarchy[current_module]["submodules"].keys())[-1]
                    hierarchy[current_module]["submodules"][last_sub] += " " + text

    return hierarchy
