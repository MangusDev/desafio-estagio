import requests

PATENTSVIEW_API = "https://api.patentsview.org/patents/query"

def search_patents(query: str, limit: int = 5):
    q = {
        "_or": [
            {"_text_any":{"patent_title": query}},
            {"_text_any":{"patent_abstract": query}}
        ]
    }
    fields = [
        "patent_number", "patent_title", "patent_abstract",
        "patent_date", "assignees.assignee_organization"
    ]
    params = {
        "q": q,
        "f": fields,
        "o": {"per_page": limit}
    }
    try:
        resp = requests.post(PATENTSVIEW_API, json=params, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        out = []
        for p in data.get("patents", []):
            out.append({
                "source": "patentsview",
                "patent_number": p.get("patent_number"),
                "title": p.get("patent_title"),
                "abstract": p.get("patent_abstract"),
                "date": p.get("patent_date"),
                "assignees": [a.get("assignee_organization") for a in p.get("assignees", []) if a.get("assignee_organization")]
            })
        return out[:limit]
    except Exception as e:
        return [{"source":"patentsview","error": str(e)}]