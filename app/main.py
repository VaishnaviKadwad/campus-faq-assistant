import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # repo root
import streamlit as st

from database import CATEGORIES, add_faq, get_all_faqs, init_db
from llm import generate_answer, llm_configured
from matcher import best_match
from prompt_engineering import (
    APPLICATION_PROMPT, DATABASE_PROMPT, NOT_FOUND_MSG, REQUIREMENT_PROMPT,
    SYSTEM_PROMPT, TESTING_PROMPT,
)
from ui_style import CSS, answer_card, esc, faq_card, hero, stat, unknown_card

st.set_page_config(page_title="Campus FAQ Assistant", page_icon="🎓", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
init_db()
# Cloud hosts can reset local files. If the knowledge base is empty, reload the sample FAQs.
if not get_all_faqs():
    from setup_db import SAMPLE_FAQS
    for _q, _a, _c in SAMPLE_FAQS:
        add_faq(_q, _a, _c)

SUGGESTIONS = [
    "What are the library timings?",
    "Where is the admission department?",
    "What is the minimum attendance?",
    "How do I contact the placement cell?",
    "Is Wi-Fi available?",
    "When is the next cultural festival?",  # intentionally unanswerable
]

st.session_state.setdefault("history", [])
st.session_state.setdefault("q_input", "")
st.session_state.setdefault("run_ask", False)


def pick_suggestion(text):
    st.session_state.q_input = text
    st.session_state.run_ask = True


# ---------------- Sidebar: Admin (Feature 1) ----------------
with st.sidebar:
    st.markdown("## 🛠️ Admin Panel")
    st.caption("Add approved answers to the knowledge base.")
    with st.form("add_faq_form", clear_on_submit=True):
        new_question = st.text_input("Question", placeholder="e.g. Where is the sports complex?")
        new_answer = st.text_area("Approved Answer", placeholder="Type the official answer...")
        new_category = st.selectbox("Category", CATEGORIES)
        if st.form_submit_button("➕ Add FAQ", type="primary"):
            ok, msg = add_faq(new_question, new_answer, new_category)
            (st.success if ok else st.error)(msg)

    with st.expander("📜 Prompt Library"):
        for title, text in [
            ("System Prompt", SYSTEM_PROMPT), ("Requirement Prompt", REQUIREMENT_PROMPT),
            ("Database Prompt", DATABASE_PROMPT), ("Application Prompt", APPLICATION_PROMPT),
            ("Testing Prompt", TESTING_PROMPT),
        ]:
            st.markdown(f"**{title}**")
            st.code(text, language="text")
    st.caption("Campus FAQ Assistant • Prompt Engineering Lab")

# ---------------- Header + stats ----------------
all_faqs = get_all_faqs()
mode_label = "🟢 LLM mode" if llm_configured() else "🟡 Mock mode (no API key)"
st.markdown(hero(mode_label), unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
c1.markdown(stat(len(all_faqs), "FAQs in knowledge base"), unsafe_allow_html=True)
c2.markdown(stat(len({f["category"] for f in all_faqs}), "Categories covered"), unsafe_allow_html=True)
asked_stat = c3.empty()  # filled after the question is processed so the count is never stale
st.write("")

tab_ask, tab_view = st.tabs(["💬 Ask a Question", "📚 View FAQ Records"])

# ---------------- Ask (Features 3, 4, 5) ----------------
with tab_ask:
    with st.form("ask_form"):
        user_question = st.text_input(
            "Enter your question", key="q_input", placeholder="e.g. What are the library timings?"
        )
        asked = st.form_submit_button("Get Answer ➜", type="primary")

    st.caption("Try one of these:")
    cols = st.columns(3)
    for i, s in enumerate(SUGGESTIONS):
        cols[i % 3].button(s, key=f"sug{i}", on_click=pick_suggestion, args=(s,), use_container_width=True)

    if asked or st.session_state.run_ask:
        st.session_state.run_ask = False
        q = st.session_state.q_input.strip()
        if len(q) < 3:
            st.warning("Please type a question first.")
        else:
            with st.spinner("Searching the FAQ knowledge base..."):
                faq, score = best_match(q, all_faqs)
            if faq is None:
                st.markdown(unknown_card(q, NOT_FOUND_MSG, score), unsafe_allow_html=True)
                st.session_state.history.insert(0, (q, "No approved answer"))
            else:
                answer, mode = generate_answer(q, faq)
                st.markdown(answer_card(q, answer, faq, score, mode), unsafe_allow_html=True)
                st.session_state.history.insert(0, (q, faq["category"]))

    asked_stat.markdown(stat(len(st.session_state.history), "Questions asked this session"), unsafe_allow_html=True)
    if st.session_state.history:
        st.markdown("##### 🕘 Recent questions")
        for q, tag in st.session_state.history[:5]:
            st.markdown(f'<div class="hist">{esc(q)} &nbsp;→&nbsp; <b>{esc(tag)}</b></div>', unsafe_allow_html=True)

# ---------------- View (Feature 2) ----------------
with tab_view:
    f1, f2 = st.columns([3, 2])
    choice = f1.radio("Filter by category", ["All"] + CATEGORIES, horizontal=True)
    search = f2.text_input("Search records", placeholder="Filter by keyword...")
    rows = get_all_faqs(choice)
    if search.strip():
        s = search.lower()
        rows = [r for r in rows if s in r["question"].lower() or s in r["answer"].lower()]
    st.write(f"Showing **{len(rows)}** FAQ(s)")

    if st.toggle("Table view", value=False):
        st.dataframe(rows, hide_index=True)
    elif rows:
        left, right = st.columns(2)
        for i, r in enumerate(rows):
            (left if i % 2 == 0 else right).markdown(faq_card(r), unsafe_allow_html=True)
    else:
        st.info("No FAQs match this filter yet.")
