"""Custom CSS + small HTML helpers for the Campus FAQ Assistant UI."""
import html

CATEGORY_COLORS = {
    "Admissions": ("#dbeafe", "#1d4ed8", "🎓"),
    "Academics": ("#ede9fe", "#6d28d9", "📚"),
    "Examination": ("#fee2e2", "#b91c1c", "📝"),
    "Library": ("#dcfce7", "#15803d", "📖"),
    "Placement": ("#fef3c7", "#b45309", "💼"),
    "Facilities": ("#cffafe", "#0e7490", "🏫"),
}

CSS = """
<style>
#MainMenu, footer {visibility: hidden;}
.block-container {padding-top: 4rem; max-width: 1100px;}

/* ---------- hero ---------- */
.hero {
  background: linear-gradient(120deg, #4f46e5 0%, #7c3aed 55%, #db2777 100%);
  border-radius: 22px; padding: 34px 38px; color: #fff; margin-bottom: 22px;
  box-shadow: 0 14px 34px rgba(79,70,229,.28); position: relative; overflow: hidden;
}
.hero:after {content:""; position:absolute; right:-60px; top:-60px; width:240px; height:240px;
  background: rgba(255,255,255,.12); border-radius: 50%;}
.hero h1 {margin:0; font-size: 2.3rem; font-weight: 800; color:#fff; padding:0;}
.hero p {margin: 8px 0 0; font-size: 1.05rem; opacity: .92; color:#fff;}
.hero .pill {display:inline-block; margin-top:14px; padding:4px 14px; border-radius:999px;
  background: rgba(255,255,255,.2); font-size:.82rem; font-weight:600; color:#fff;}

/* ---------- stat cards ---------- */
.stat {background:#fff; border-radius:16px; padding:16px 18px; border:1px solid #e2e8f0;
  box-shadow:0 2px 8px rgba(15,23,42,.05);}
.stat .n {font-size:1.7rem; font-weight:800; color:#4f46e5; line-height:1.1;}
.stat .l {font-size:.82rem; color:#64748b; font-weight:600; text-transform:uppercase; letter-spacing:.04em;}

/* ---------- answer cards ---------- */
.answer {background:#fff; border-radius:18px; padding:22px 26px; border:1px solid #e2e8f0;
  border-left:6px solid #4f46e5; box-shadow:0 8px 24px rgba(15,23,42,.08); margin-top:14px;}
.answer.unknown {border-left-color:#f59e0b; background:#fffbeb;}
.answer .q {font-size:.85rem; color:#64748b; font-weight:600; margin-bottom:6px;}
.answer .a {font-size:1.12rem; line-height:1.6; color:#0f172a;}
.answer .meta {margin-top:14px; display:flex; gap:10px; flex-wrap:wrap; align-items:center;
  font-size:.82rem; color:#475569;}
.badge {display:inline-block; padding:3px 12px; border-radius:999px; font-size:.78rem; font-weight:700;}
.bar {height:8px; width:140px; background:#e2e8f0; border-radius:999px; overflow:hidden; display:inline-block;
  vertical-align:middle;}
.bar > span {display:block; height:100%; background:linear-gradient(90deg,#4f46e5,#db2777);}

/* ---------- faq cards ---------- */
.faq {background:#fff; border:1px solid #e2e8f0; border-radius:16px; padding:16px 18px; margin-bottom:14px;
  box-shadow:0 2px 8px rgba(15,23,42,.04); height: 100%;}
.faq .fq {font-weight:700; color:#0f172a; margin:8px 0 6px;}
.faq .fa {color:#475569; font-size:.93rem; line-height:1.5;}
.faq .fd {color:#94a3b8; font-size:.75rem; margin-top:10px;}

/* ---------- history ---------- */
.hist {padding:8px 12px; border-radius:10px; background:#eef2ff; margin-bottom:6px; font-size:.88rem; color:#3730a3;}

/* ---------- widgets ---------- */
div[data-testid="stForm"] {border:none; background:#fff; border-radius:18px; padding:18px 20px;
  box-shadow:0 2px 12px rgba(15,23,42,.07); border:1px solid #e2e8f0;}
.stButton > button, div[data-testid="stFormSubmitButton"] > button {
  border-radius:12px; font-weight:600; border:1px solid #c7d2fe; transition: all .15s ease;}
.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
  border-color:#4f46e5; color:#4f46e5; transform: translateY(-1px);}
div[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"] {
  background:linear-gradient(120deg,#4f46e5,#7c3aed); color:#fff; border:none;}
div[data-testid="stFormSubmitButton"] > button[kind="primaryFormSubmit"]:hover {color:#fff; filter:brightness(1.08);}
section[data-testid="stSidebar"] {background:#eef2ff; border-right:1px solid #e0e7ff;}
button[data-baseweb="tab"] {font-weight:700; font-size:1rem;}
</style>
"""


def esc(text):
    return html.escape(str(text), quote=True)


def badge(category):
    bg, fg, icon = CATEGORY_COLORS.get(category, ("#e2e8f0", "#334155", "•"))
    return f'<span class="badge" style="background:{bg};color:{fg}">{icon} {esc(category)}</span>'


def hero(mode_label):
    return f"""<div class="hero"><h1>🎓 Campus FAQ Assistant</h1>
<p>Instant, consistent answers from the college's approved FAQ knowledge base.</p>
<span class="pill">{esc(mode_label)}</span></div>"""


def stat(number, label):
    return f'<div class="stat"><div class="n">{esc(number)}</div><div class="l">{esc(label)}</div></div>'


def answer_card(question, answer, faq, score, mode):
    pct = max(5, min(100, int(score * 100)))
    return f"""<div class="answer"><div class="q">You asked: {esc(question)}</div>
<div class="a">{esc(answer)}</div>
<div class="meta">{badge(faq['category'])}
<span>Match confidence <span class="bar"><span style="width:{pct}%"></span></span> {pct}%</span>
<span>• Source: <i>{esc(faq['question'])}</i></span>
<span>• Updated {esc(faq['last_updated'])}</span><span>• Mode: <b>{esc(mode)}</b></span></div></div>"""


def unknown_card(question, message, score):
    return f"""<div class="answer unknown"><div class="q">You asked: {esc(question)}</div>
<div class="a">🔍 {esc(message)}</div>
<div class="meta"><span>No approved FAQ was similar enough (best similarity {score:.2f}), so nothing was invented.</span></div></div>"""


def faq_card(f):
    return f"""<div class="faq">{badge(f['category'])}<div class="fq">{esc(f['question'])}</div>
<div class="fa">{esc(f['answer'])}</div><div class="fd">ID {f['faq_id']} • Updated {esc(f['last_updated'])}</div></div>"""
