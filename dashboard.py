"""Dashboard page and sidebar navigation."""
import html
from urllib.parse import quote_plus

import streamlit as st

PAGES = [
    ("Dashboard", "dashboard"),
    ("Career Path", "explore"),
    ("Career Guidance", "psychology"),
    ("Mentorship", "groups"),
    ("Skill Lab", "school"),
    ("Activity", "history"),
]

CSS = """
<style>
[class*="st-key-nav_"] button { justify-content: flex-start; border: none;
    background: transparent !important; box-shadow: none; animation: none !important; color: #c3cede; }
[class*="st-key-nav_"] button:hover { background: rgba(99,102,241,.15) !important; }
[class*="st-key-nav_"] button[kind="primary"] { background: #3a3768 !important;
    border-left: 3px solid #818cf8; color: #fff; }
.dash-h { font-size: 1.9rem; font-weight: 700; margin: 0; }
.dash-sub { color: #8b98ad; margin: 2px 0 14px; }
.d-panel { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 20px; margin-bottom: 14px; color: #0f172a; box-shadow: 0 2px 8px rgba(15,23,42,.04); }
.d-title { color: #0f172a; font-weight: 600; font-size: 1.05rem; margin-bottom: 14px; }
.d-row { margin-bottom: 14px; color: #0f172a; }
.d-row-top { display: flex; justify-content: space-between; font-size: .92rem; color: #0f172a; }
.d-note { color: #64748b; font-size: .8rem; margin-top: 4px; }
.d-ai { background: #eef2ff; border: 1px solid #c7d2fe;
    border-radius: 12px; padding: 14px; font-size: .88rem; line-height: 1.55; color: #334155; }
.d-ai b { color: #4338ca; display: block; margin-bottom: 6px; }
.d-act { padding: 8px 0 8px 14px; border-left: 2px solid #6366f1; margin-bottom: 8px; font-size: .88rem; color: #334155; }
.job-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 12px; }
.job-card { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 12px; padding: 14px; color: #0f172a;
    transition: transform .2s, border-color .2s; }
.job-card:hover { transform: translateY(-3px); border-color: #6366f1; }
.job-card a { color: #4338ca; font-size: .8rem; margin-right: 10px; }
</style>
"""


def _go(page: str) -> None:
    st.session_state["page"] = page


def sidebar_nav(is_admin: bool = False) -> str:
    st.markdown(CSS, unsafe_allow_html=True)
    st.session_state.setdefault("page", "Dashboard")
    pages = PAGES + ([("Database", "storage")] if is_admin else [])
    for name, icon in pages:
        st.button(
            name, key=f"nav_{name}", icon=f":material/{icon}:", on_click=_go, args=(name,),
            type="primary" if st.session_state["page"] == name else "secondary",
            use_container_width=True,
        )
    return st.session_state["page"]


def _bar_color(pct: int) -> str:
    return "#22c55e" if pct >= 80 else "#f59e0b" if pct >= 60 else "#f97316"


def dashboard(user: dict, report, analyses: list[dict]) -> None:
    first = html.escape(user["full_name"].split()[0])
    head, btn = st.columns([4, 1])
    head.markdown(
        f'<p class="dash-h">Welcome back, {first}</p>'
        '<p class="dash-sub">Here is where your career path stands today.</p>',
        unsafe_allow_html=True,
    )
    btn.button("Take assessment", key="dash_take", type="primary", on_click=_go, args=("Career Path",))

    if report is None or not report.top_roles:
        st.info("No results yet. Click **Take assessment** to analyze your profile.")
        return

    top = report.top_roles[0]
    total = len(top.matched_skills) + len(top.missing_skills)
    ready = round(100 * len(top.matched_skills) / total) if total else 0
    cards = [
        ("Career readiness", f"{ready}%", f"Skills matched for {top.role_title}"),
        ("Top match", f"{top.match_percentage}%", top.role_title),
        ("Skills detected", str(len(report.extracted_skills)), "From your profile"),
        ("Reports saved", str(len(analyses)), "In your history"),
    ]
    boxes = "".join(
        f'<div class="metric-box"><div class="metric-lbl">{a}</div><div class="metric-num">{b}</div>'
        f'<div class="metric-meta">{html.escape(c)}</div></div>'
        for a, b, c in cards
    )
    st.markdown(f'<div class="metrics-row">{boxes}</div>', unsafe_allow_html=True)

    left, right = st.columns([2, 1])
    rows = "".join(
        f'<div class="d-row"><div class="d-row-top"><span>{html.escape(r.role_title)}</span>'
        f'<span>{r.match_percentage}%</span></div>'
        f'<div class="bar-bg"><div class="bar-fg" style="width:{min(r.match_percentage, 100)}%;'
        f'background:{_bar_color(r.match_percentage)}"></div></div>'
        f'<div class="d-note">{html.escape(r.reason_for_fit[:110])}…</div></div>'
        for r in report.top_roles
    )
    left.markdown(
        f'<div class="d-panel"><div class="d-title">Top career matches</div>{rows}</div>',
        unsafe_allow_html=True,
    )
    right.markdown(
        '<div class="d-panel"><div class="d-title">AI summary</div><div class="d-ai">'
        f"<b>{html.escape(top.role_title)}</b>{html.escape(top.reason_for_fit)}</div></div>",
        unsafe_allow_html=True,
    )

    left2, right2 = st.columns(2)
    recent = "".join(
        f'<div class="d-act"><b>{html.escape(a["top_role"])}</b> ({a["top_match"]}%)'
        f'<div class="d-note">{a["created_at"]} · {html.escape(a["experience_level"])}</div></div>'
        for a in analyses[:4]
    )
    left2.markdown(
        f'<div class="d-panel"><div class="d-title">Recent activity</div>{recent}</div>',
        unsafe_allow_html=True,
    )
    steps = "".join(
        f'<div class="d-act"><b>{html.escape(s)}</b></div>' for s in top.four_phase_roadmap[:3]
    )
    right2.markdown(
        f'<div class="d-panel"><div class="d-title">Your next steps</div>{steps}</div>',
        unsafe_allow_html=True,
    )

    jobs = ""
    for r in report.top_roles:
        q = quote_plus(r.role_title)
        slug = "-".join(r.role_title.lower().split())
        jobs += (
            f'<div class="job-card"><b>{html.escape(r.role_title)}</b>'
            f'<div class="d-note">Search current openings</div><div style="margin-top:8px">'
            f'<a href="https://www.linkedin.com/jobs/search/?keywords={q}" target="_blank">LinkedIn</a>'
            f'<a href="https://www.naukri.com/{quote_plus(slug)}-jobs" target="_blank">Naukri</a>'
            f'<a href="https://in.indeed.com/jobs?q={q}" target="_blank">Indeed</a></div></div>'
        )
    st.markdown(
        f'<div class="d-panel"><div class="d-title">Find jobs for your matches</div>'
        f'<div class="job-grid">{jobs}</div></div>',
        unsafe_allow_html=True,
    )
