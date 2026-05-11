from ddgs import DDGS


def web_search(query: str) -> str:
    try:
        results = list(DDGS().text(query, max_results=3))
        if results:
            lines = []
            for r in results:
                title = r.get("title", "")
                body = r.get("body", "")
                href = r.get("href", "")
                lines.append(f"• {title}\n  {body}\n  {href}")
            return "\n\n".join(lines)
        return ""
    except Exception as e:
        return ""
