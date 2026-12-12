"""Keyword / similarity matching (Feature 3).

The old get_faqs_by_keyword() ran  question LIKE '%<whole sentence>%',  which only
matches when the student's ENTIRE sentence appears inside a stored question.
This matcher instead scores every FAQ on shared meaningful words and abstains
when the score is too low.
"""
import math
import re
from collections import Counter
from difflib import SequenceMatcher

STOPWORDS = {
    "a", "an", "the", "is", "are", "am", "was", "do", "does", "did", "i", "me", "my", "we", "you",
    "your", "can", "could", "will", "would", "should", "to", "of", "in", "on", "at", "for", "and",
    "or", "it", "this", "that", "what", "where", "when", "how", "who", "which", "why", "there",
    "any", "get", "campus", "college", "process", "procedure", "apply", "know", "info",
    "information", "have", "has", "be", "about", "tell", "please", "need", "want", "from", "with",
    "available", "exact", "much", "many", "typically", "next",
}
# Map common variants onto one canonical word.
SYNONYMS = {
    "timing": "time", "timings": "time", "hours": "time", "schedule": "time", "open": "time",
    "opening": "time", "department": "office", "dept": "office", "section": "office",
    "exam": "examination", "exams": "examination", "test": "examination",
    "attendence": "attendance", "reevaluation": "revaluation", "re-evaluation": "revaluation",
    "recheck": "revaluation", "result": "result", "announced": "declared", "released": "declared",
    "published": "declared", "job": "placement", "jobs": "placement", "recruitment": "placement",
    "recruiter": "company", "recruiters": "company", "companies": "company",
    "wifi": "wi-fi", "internet": "wi-fi", "cafeteria": "canteen", "food": "canteen",
    "mess": "canteen", "eat": "canteen", "lunch": "canteen", "breakfast": "canteen",
    "docs": "document", "documents": "document", "email": "contact", "phone": "contact",
    "number": "contact", "fees": "fee", "cost": "fee", "price": "fee", "reserve": "book",
    "borrow": "book", "books": "book", "hostels": "hostel", "dorm": "hostel",
    "requirement": "requirement", "requirements": "requirement", "eligibility": "requirement",
    "working": "time", "located": "location", "locate": "location", "find": "location",
}


def _stem(w):
    if len(w) > 5 and w.endswith("ies"):
        return w[:-3] + "y"
    for suf in ("ing", "es", "ed", "s"):
        if len(w) > 4 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def tokenize(text):
    words = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)?", (text or "").lower())
    out = []
    for w in words:
        if w in STOPWORDS or len(w) < 2:
            continue
        out.append(_stem(SYNONYMS.get(w, w)))
    return out


def best_match(query, faqs, threshold=0.5):
    """Return (faq_dict or None, score). None means 'abstain'."""
    q_tokens = set(tokenize(query))
    if not q_tokens or not faqs:
        return None, 0.0

    docs = []
    for f in faqs:
        q_t = set(tokenize(f["question"]))
        a_t = set(tokenize(f["answer"])) | set(tokenize(f["category"]))
        docs.append((q_t, a_t))

    n = len(docs)
    df = Counter()
    for q_t, a_t in docs:
        df.update(q_t | a_t)

    def idf(t):  # words unseen in the KB get the highest weight -> unknown topics abstain
        return math.log((n + 1) / (df.get(t, 0) + 0.5)) + 1

    total = sum(idf(t) for t in q_tokens)
    best, best_score = None, 0.0
    for f, (q_t, a_t) in zip(faqs, docs):
        covered = sum(idf(t) * (1.0 if t in q_t else 0.5 if t in a_t else 0.0) for t in q_tokens)
        coverage = covered / total
        ratio = SequenceMatcher(None, query.lower(), f["question"].lower()).ratio()
        score = 0.85 * coverage + 0.15 * ratio
        if score > best_score:
            best, best_score = f, score
    return (best, best_score) if best_score >= threshold else (None, best_score)
