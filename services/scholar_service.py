from scholarly import scholarly
from utils.text import safe_trim

def search_scholar(query: str, limit: int = 5):
    results = []
    try:
        search_iter = scholarly.search_pubs(query)
        for i, pub in enumerate(search_iter):
            if i >= limit:
                break
            bib = pub.get("bib", {})
            title = bib.get("title")
            authors = ", ".join(bib.get("author", [])) if isinstance(bib.get("author"), list) else bib.get("author")
            year = bib.get("pub_year") or bib.get("year")
            venue = bib.get("venue")
            url = pub.get("eprint_url") or pub.get("pub_url")
            citations = pub.get("num_citations")
            abstract = bib.get("abstract")
            results.append({
                "source": "scholar",
                "title": title,
                "authors": authors,
                "year": year,
                "venue": venue,
                "url": url,
                "citations": citations,
                "abstract": safe_trim(abstract, 500) if abstract else None
            })
    except Exception as e:
        results.append({"source": "scholar", "error": str(e)})
    return results