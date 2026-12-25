from app.data import EVIDENCE

def retrieve(query: str, limit: int = 3):
    terms = {x.lower() for x in query.replace("?", " ").replace(",", " ").split() if len(x) > 2}
    scored = []
    for doc in EVIDENCE:
        haystack = " ".join([doc["title"], doc["summary"], " ".join(doc["tags"])]).lower()
        score = sum(1 for term in terms if term in haystack)
        if score:
            scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [doc for _, doc in scored[:limit]]

def answer_query(query: str):
    docs = retrieve(query)
    if not docs:
        return {
            "answer": "I could not find a matching item in the current demo evidence catalogue. Add a relevant, reviewed source before making a recommendation.",
            "sources": [],
            "mode": "keyword retrieval MVP; no generative model is connected"
        }
    bullets = "\n".join(f"- {d['title']}: {d['summary']}" for d in docs)
    return {
        "answer": "Relevant evidence from the current catalogue:\n" + bullets +
                  "\n\nTreat these as general evidence leads. Local suitability, costs and impact must be validated.",
        "sources": [{"id": d["id"], "title": d["title"], "publisher": d["publisher"], "url": d["url"]} for d in docs],
        "mode": "keyword retrieval MVP; no generative model is connected"
    }
