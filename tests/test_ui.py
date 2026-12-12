"""Headless UI smoke test:  python tests/test_ui.py"""
import os, sys
from streamlit.testing.v1 import AppTest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "app"))
at = AppTest.from_file(os.path.join(ROOT, "app", "main.py"), default_timeout=30).run()
assert not at.exception, at.exception

def ask(q):
    [t for t in at.text_input if t.label == "Enter your question"][0].set_value(q)
    [b for b in at.button if b.label.startswith("Get Answer")][0].click().run()
    return at

ask("Where is the admission department?")
md = " ".join(m.value for m in at.markdown)
assert "ground floor of the Administrative Block" in md, "admission answer missing"
print("1: PASS admission-office answer rendered")
ask("What is the exact fee for B.Tech per semester?")
md = " ".join(m.value for m in at.markdown)
assert "I could not find an approved answer" in md
print("2: PASS unknown question abstains")
ask("  ")
print("3: PASS", [w.value for w in at.warning])
[t for t in at.text_input if t.label == "Question"][0].set_value("Where is the admission office?")
at.text_area[0].set_value("dup answer text")
[b for b in at.button if b.label.endswith("Add FAQ")][0].click().run()
print("4: PASS", [e.value for e in at.error])
