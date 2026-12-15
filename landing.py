"""Landing page shown above the sign-in form."""
import streamlit as st

CSS = """
<style>
.lp { text-align: center; padding: 30px 0 10px; }
.lp-badge { display: inline-block; padding: 6px 14px; border-radius: 999px; font-size: .8rem;
    border: 1px solid rgba(45,212,191,.4); color: #5eead4; }
.lp-title { font-size: clamp(2rem, 5vw, 3.4rem); font-weight: 800; line-height: 1.15; margin: 18px 0 10px; }
.lp-title span { color: #2dd4bf; }
.lp-sub { color: #9aa7bc; font-size: 1.05rem; }
.lp-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin: 18px 0; }
.lp-card { background: #111622; border: 1px solid #1f293d; border-radius: 16px; padding: 22px;
    text-align: left; transition: transform .25s, border-color .25s; }
.lp-card:hover { transform: translateY(-6px); border-color: #2dd4bf; }
.lp-card b { display: block; font-size: 1.05rem; margin: 8px 0 6px; }
.lp-card p { color: #9aa7bc; font-size: .88rem; margin: 0; }
.lp-icon { font-size: 1.7rem; }
.lp-head { font-size: 1.5rem; font-weight: 700; margin-top: 30px; }
</style>
"""


def _cards(items) -> str:
    body = "".join(
        f'<div class="lp-card"><div class="lp-icon">{icon}</div><b>{title}</b><p>{text}</p></div>'
        for icon, title, text in items
    )
    return f'<div class="lp-grid">{body}</div>'


def landing() -> None:
    features = [
        ("🎯", "Career Matching", "See your three strongest roles based on your skills."),
        ("📄", "Resume Analysis", "Upload a PDF and find the skills you have and the ones you need."),
        ("🗺️", "Learning Roadmap", "Follow a clear four-phase plan for each role."),
    ]
    steps = [
        ("1️⃣", "Create an account", "Sign up in under a minute."),
        ("2️⃣", "Share your profile", "Upload a resume or type your skills."),
        ("3️⃣", "Get your path", "Review matches, gaps and next steps."),
    ]
    st.markdown(
        CSS
        + '<div class="lp"><div class="lp-badge">✨ AI Career Guidance System</div>'
        + '<div class="lp-title">Find the career that<br><span>fits you best</span></div>'
        + '<div class="lp-sub">Turn your skills into a clear plan. Sign in below to begin.</div></div>'
        + _cards(features)
        + '<div class="lp lp-head">How it works</div>'
        + _cards(steps),
        unsafe_allow_html=True,
    )
