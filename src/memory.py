import os
import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

MEMORY_FILE = "data/memory.json"

def _tokens(text: str) -> list[str]:
    """Shabdo ko chhota karke deta hai, taaki qubits aur qubit ek ho jayein."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return [word[:-1] if len(word) > 3 and word.endswith("s") else word for word in words]

def _load() -> list[dict]:
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _save(records: list[dict]) -> None:
    os.makedirs("data", exist_ok=True)
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

def save_to_memory(topic: str, report: str) -> None:
    """Report ko memory me save karta hai."""
    records = _load()
    records.append({"topic": topic, "report": report})
    _save(records)
    print(f"Memory me save ho gaya: {topic}")

def search_memory(query: str, n_results: int = 2) -> list[str]:
    """TF-IDF se memory me sabse milti-julti purani report dhundta hai."""
    records = _load()
    if not records:
        return []

    documents = [record["report"] for record in records]

    vectorizer = TfidfVectorizer(analyzer=_tokens)
    vectors = vectorizer.fit_transform(documents + [query])

    scores = cosine_similarity(vectors[-1], vectors[:-1])[0]
    ranked = sorted(range(len(documents)), key=lambda i: scores[i], reverse=True)

    return [documents[i] for i in ranked[:n_results] if scores[i] > 0]

def memory_count() -> int:
    """Memory me kul kitni report hain."""
    return len(_load())