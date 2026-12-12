import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "app"))
from matcher import best_match  # noqa: E402
from setup_db import SAMPLE_FAQS, UNANSWERED_TEST_QUESTIONS  # noqa: E402

FAQS = [{"question": q, "answer": a, "category": c} for q, a, c in SAMPLE_FAQS]
SHOULD_MATCH = {
    "Where is the admission department?": "Where is the admission office?",
    "What are the library timings?": "What are the library working hours?",
    "library timings": "What are the library working hours?",
    "when will results be announced": "When will the exam results be declared?",
    "minimum attendence needed": "What is the minimum attendance required?",
    "how to contact placement": "How do I contact the placement cell?",
    "is there wifi": "Is Wi-Fi available on campus?",
    "revaluation process": "What is the re-evaluation process?",
    "where can I eat": "Where is the canteen located?",
    "is hostel available": "What are the hostel facilities available?",
    "how many credits to graduate": "How many credits are required to graduate?",
}
fails = 0
for q, expected in SHOULD_MATCH.items():
    f, s = best_match(q, FAQS)
    ok = f is not None and f["question"] == expected
    fails += not ok
    print("PASS" if ok else "FAIL", f"{s:.2f}", "|", q, "->", f and f["question"])
for q in UNANSWERED_TEST_QUESTIONS + ["What is the weather today?", "Who won the cricket match?", "asdf", "how are you"]:
    f, s = best_match(q, FAQS)
    ok = f is None
    fails += not ok
    print("PASS" if ok else "FAIL", f"{s:.2f}", "| (should abstain)", q, "->", f and f["question"])
print("\nAll tests passed." if not fails else f"\n{fails} test(s) failed.")
sys.exit(1 if fails else 0)
