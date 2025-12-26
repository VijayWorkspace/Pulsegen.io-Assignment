from processor.normalizer import normalize_title

def generate_modules(sections):
    modules = {}

    for sec in sections:
        module_name = normalize_title(sec["title"])

        # Fallback description
        description_text = " ".join(sec["content"]).strip()
        if not description_text:
            description_text = f"Documentation related to {module_name}."

        if module_name not in modules:
            modules[module_name] = {
                "Description": description_text,
                "Submodules": {}
            }

        for sub in sec["subsections"]:
            sub_name = normalize_title(sub["title"])
            sub_desc = " ".join(sub["content"]).strip()

            if not sub_desc:
                sub_desc = f"Details and guidance for {sub_name}."

            modules[module_name]["Submodules"][sub_name] = sub_desc

    # ALWAYS return modules
    output = []
    for m, data in modules.items():
        output.append({
            "module": m,
            "Description": data["Description"],
            "Submodules": data["Submodules"]
        })

    return output
