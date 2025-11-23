from Bio import Entrez
from utils.text import safe_trim

def configure_entrez(email: str):
    Entrez.email = email

def search_pubmed(query: str, limit: int = 5):
    results = []
    try:
        handle = Entrez.esearch(db="pubmed", term=query, retmax=limit, sort="relevance")
        record = Entrez.read(handle)
        ids = record.get("IdList", [])
        if not ids:
            return results
        summaries = Entrez.esummary(db="pubmed", id=",".join(ids))
        data = Entrez.read(summaries)
        for item in data:
            title = item.get("Title")
            journal = item.get("FullJournalName") or item.get("Source")
            year = item.get("PubDate", "").split(" ")[0]
            authors = item.get("Authors", [])
            authors_str = ", ".join(a.get("Name") for a in authors if a.get("Name"))
            pmid = item.get("Id")
            url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/" if pmid else None

            # Busca abstract via efetch (pode ser lento)
            abstract = None
            try:
                efetch = Entrez.efetch(db="pubmed", id=pmid, rettype="abstract", retmode="text")
                abstract_text = efetch.read()
                abstract = safe_trim(abstract_text, 900)
            except Exception:
                pass

            results.append({
                "source": "pubmed",
                "title": title,
                "authors": authors_str,
                "journal": journal,
                "year": year,
                "url": url,
                "abstract": abstract
            })
    except Exception as e:
        results.append({"source":"pubmed","error": str(e)})
    return results