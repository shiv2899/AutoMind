from ddgs import DDGS

def web_search(query: str, max_results: int = 5) -> str:
    """
    Web par search karke top results ko text me badal kar deta hai.
    Agent isi text ko padhkar jawab banayega.
    """
    try:
        results = DDGS().text(query, max_results=max_results)
    except Exception as e:
        return f"Search me error aaya: {e}"

    if not results:
        return "Is topic par koi result nahi mila."

    output = []
    for i, result in enumerate(results, start=1):
        title = result.get("title", "")
        body = result.get("body", "")
        link = result.get("href", "")

        if link.startswith("http"):
            output.append(f"{i}. {title}\n{body}\nSource: {link}\n")
        else:
            output.append(f"{i}. {title}\n{body}\n")

    return "\n".join(output)