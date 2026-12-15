"""CareerAI - entry point: light SaaS landing, auth, onboarding and navigation shell."""
import html

import streamlit as st
import streamlit.components.v1 as components

import assessment
import db
import pages_extra

st.set_page_config(page_title="CAREER_AI", page_icon="📈", layout="wide")
db.init_db()

CSS = """
<style>
@keyframes authSlideIn {
    0% {
        opacity: 0;
        transform: translateY(16px) scale(0.985);
        filter: blur(4px);
    }
    100% {
        opacity: 1;
        transform: translateY(0) scale(1);
        filter: blur(0);
    }
}
@keyframes shimmerBar {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

/* Animated pill switcher for Sign In / Create Account */
div[data-testid="stRadio"]:has(input[aria-label="Sign In"]) > div[role="radiogroup"] {
    background: #eef2ff;
    padding: 5px;
    border-radius: 12px;
    border: 1px solid #c7d2fe;
    display: flex;
    justify-content: center;
    gap: 6px;
    margin-bottom: 12px;
}
div[data-testid="stRadio"]:has(input[aria-label="Sign In"]) label {
    flex: 1;
    justify-content: center;
    padding: 8px 14px;
    border-radius: 9px;
    transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    cursor: pointer;
}
div[data-testid="stRadio"]:has(input[aria-label="Sign In"]) label:hover {
    background: rgba(79, 70, 229, 0.08);
}

/* Animated auth form card */
[data-testid="stForm"] {
    position: relative;
    overflow: hidden;
    background: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 18px !important;
    padding: 26px 24px 22px !important;
    box-shadow: 0 18px 38px -12px rgba(79, 70, 229, 0.14), 0 6px 16px rgba(15, 23, 42, 0.05) !important;
    animation: authSlideIn 0.45s cubic-bezier(0.22, 1, 0.36, 1) both;
}
[data-testid="stForm"]::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, #4f46e5, #818cf8, #c084fc, #4f46e5);
    background-size: 200% 200%;
    animation: shimmerBar 4s ease infinite;
}

/* Smooth input focus & button sheen */
[data-testid="stTextInput"] input {
    transition: transform 0.18s ease, border-color 0.2s ease, box-shadow 0.2s ease !important;
}
[data-testid="stTextInput"] input:focus {
    transform: translateY(-1px);
    border-color: #4f46e5 !important;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.15) !important;
}
div[data-testid="stFormSubmitButton"] > button[kind="primary"] {
    transition: transform 0.2s ease, box-shadow 0.2s ease, background 0.2s ease !important;
}
div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(79, 70, 229, 0.32) !important;
}
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes floatSlow {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}

.stApp {
    background: #f6f7fb;
    color: #0f172a;
    font-family: Inter, system-ui, -apple-system, sans-serif;
}

#MainMenu, footer { visibility: hidden; }

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e5e7eb;
}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.35rem;
}

/* Top bar & hero alignment */
.brand-logo {
    font-weight: 800;
    font-size: 1.15rem;
    color: #4f46e5;
    letter-spacing: -0.02em;
    line-height: 1.2;
}
.top-links {
    display: flex;
    gap: 24px;
    color: #475569;
    font-size: 0.9rem;
    font-weight: 500;
    align-items: center;
}
.hero-wrap {
    text-align: center;
    max-width: 780px;
    margin: 14px auto 8px;
    padding: 4px 12px 0;
    animation: fadeSlideUp .55s ease-out both;
}
.pill-badge {
    display: inline-block;
    background: #eef2ff;
    color: #4338ca;
    border: 1px solid #c7d2fe;
    border-radius: 999px;
    padding: 4px 12px;
    font-size: 0.74rem;
    font-weight: 600;
    margin-bottom: 12px;
}
.hero-h1 {
    font-size: clamp(2.2rem, 5vw, 3.6rem);
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -0.03em;
    color: #0f172a;
    margin: 0 0 12px;
}
.hero-sub {
    color: #64748b;
    font-size: 1.02rem;
    line-height: 1.55;
    max-width: 520px;
    margin: 0 auto 10px;
}
.social-proof {
    color: #64748b;
    font-size: 0.8rem;
    margin-top: 6px;
}

/* Showcase card */
.showcase-box {
    position: relative;
    max-width: 720px;
    margin: 22px auto 44px;
    background: linear-gradient(135deg, #0b2538 0%, #0f3d52 55%, #12283d 100%);
    border-radius: 20px;
    padding: 32px 26px;
    box-shadow: 0 22px 45px -15px rgba(15, 23, 42, 0.22);
    border: 1px solid rgba(255, 255, 255, 0.12);
    animation: fadeSlideUp .7s ease-out both;
}
.showcase-visual {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    align-items: center;
    margin: 12px 0;
}
.holo-panel {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(125, 211, 252, 0.28);
    border-radius: 14px;
    padding: 18px 14px;
    text-align: center;
}
.holo-panel b {
    display: block;
    font-size: 1.25rem;
    color: #ffffff;
    margin-bottom: 4px;
}
.holo-panel span {
    font-size: 0.78rem;
    color: #bae6fd;
}
.float-chip {
    background: #ffffff;
    color: #0f172a;
    border-radius: 12px;
    padding: 10px 14px;
    box-shadow: 0 12px 24px rgba(15, 23, 42, 0.18);
    border: 1px solid #cbd5e1;
    font-size: 0.8rem;
    font-weight: 600;
    animation: floatSlow 4s ease-in-out infinite;
}
.chip-bar {
    height: 5px;
    width: 100%;
    background: #e2e8f0;
    border-radius: 999px;
    margin-top: 6px;
    overflow: hidden;
}
.chip-bar > div {
    height: 100%;
    width: 86%;
    background: #10b981;
    border-radius: 999px;
}

/* Sections & cards */
.sec-wrap {
    max-width: 960px;
    margin: 0 auto 40px;
    padding: 28px 0 8px;
    border-top: 1px solid #e5e7eb;
    animation: fadeSlideUp .65s ease-out both;
}
.sec-title {
    text-align: center;
    font-size: 1.65rem;
    font-weight: 800;
    color: #0f172a;
    margin: 0 0 6px;
    letter-spacing: -0.02em;
}
.sec-sub {
    text-align: center;
    color: #64748b;
    font-size: 0.92rem;
    margin: 0 0 26px;
}
.three-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 18px;
    align-items: stretch;
}
.ui-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 22px;
    height: 100%;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    transition: transform .22s ease, border-color .22s ease, box-shadow .22s ease;
}
.ui-card:hover {
    transform: translateY(-4px);
    border-color: #4f46e5;
    box-shadow: 0 12px 24px rgba(79, 70, 229, 0.09);
}
.icon-sq {
    width: 34px;
    height: 34px;
    border-radius: 9px;
    background: #eef2ff;
    color: #4f46e5;
    display: grid;
    place-items: center;
    font-weight: 700;
    font-size: 0.95rem;
    margin-bottom: 14px;
}
.step-num {
    color: #4f46e5;
    font-weight: 700;
    font-size: 0.8rem;
    margin-bottom: 10px;
}
.ui-card b {
    display: block;
    font-size: 1rem;
    color: #0f172a;
    margin-bottom: 6px;
}
.ui-card p {
    color: #64748b;
    font-size: 0.86rem;
    line-height: 1.5;
    margin: 0;
}

/* High-contrast light inputs, radio, forms & buttons */
label, .stMarkdown h1, .stMarkdown h2, .stMarkdown h3, .stMarkdown h4 {
    color: #0f172a !important;
}
[data-testid="stRadio"] label,
[data-testid="stRadio"] span {
    color: #0f172a !important;
    font-weight: 500;
}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] > div > div {
    background-color: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 2px rgba(79, 70, 229, 0.18) !important;
}
[data-testid="stForm"] {
    background: #ffffff !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 16px !important;
    padding: 22px !important;
    box-shadow: 0 10px 28px rgba(15, 23, 42, 0.06) !important;
}
[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 14px 16px;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    transition: transform .2s ease, border-color .2s ease;
}
[data-testid="stMetric"]:hover {
    transform: translateY(-2px);
    border-color: #4f46e5;
}

div.stButton > button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button[kind="primary"] {
    background: #4f46e5 !important;
    color: #ffffff !important;
    border: 1px solid #4f46e5 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}
div.stButton > button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button[kind="primary"]:hover {
    background: #4338ca !important;
    border-color: #4338ca !important;
    color: #ffffff !important;
}
div.stButton > button[kind="secondary"] {
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #cbd5e1 !important;
    border-radius: 10px !important;
    font-weight: 500 !important;
}
div.stButton > button[kind="secondary"]:hover {
    border-color: #4f46e5 !important;
    color: #4f46e5 !important;
    background: #eef2ff !important;
}

/* Sidebar nav */
[class*="st-key-nav_"] button {
    justify-content: flex-start;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.52rem 0.75rem !important;
    background: transparent !important;
    color: #334155 !important;
    transition: background .18s ease, transform .18s ease, color .18s ease;
}
[class*="st-key-nav_"] button:hover {
    background: #eef2ff !important;
    color: #4f46e5 !important;
    transform: translateX(3px);
}
[class*="st-key-nav_"] button[kind="primary"] {
    background: #eef2ff !important;
    border-left: 3px solid #4f46e5 !important;
    color: #4f46e5 !important;
    font-weight: 600 !important;
}

.avatar {
    width: 50px;
    height: 50px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    font-weight: 700;
    color: #ffffff;
    background: linear-gradient(135deg, #4f46e5, #6366f1);
    margin-bottom: 8px;
}

.site-footer {
    max-width: 960px;
    margin: 36px auto 16px;
    padding: 18px 4px;
    border-top: 1px solid #cbd5e1;
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    color: #334155;
    font-size: 0.84rem;
    font-weight: 500;
}

/* Force a consistent light theme across Streamlit's own containers. */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
header[data-testid="stHeader"] {
    background: #f6f7fb !important;
    color: #0f172a !important;
}
header[data-testid="stHeader"] { background: #f6f7fb !important; }
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {
    background: #ffffff !important;
    color: #0f172a !important;
}
/* Streamlit text widgets, chat messages, captions and metric values. */
.stApp p, .stApp span, .stApp label, .stApp li,
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"],
[data-testid="stCaptionContainer"],
[data-testid="stMarkdownContainer"] {
    color: #0f172a;
}
[data-testid="stMetricValue"] { color: #0f172a !important; }
[data-testid="stMetricLabel"] { color: #475569 !important; }
[data-testid="stChatMessage"] {
    background: #ffffff !important;
    color: #0f172a !important;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
}
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] textarea,
[data-testid="stTextArea"] textarea {
    background: #ffffff !important;
    color: #0f172a !important;
    border-color: #cbd5e1 !important;
}
[data-testid="stChatInput"] textarea::placeholder,
[data-testid="stTextInput"] input::placeholder {
    color: #64748b !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #334155 !important;
}
/* Keep normal Streamlit toolbar controls visible without a black strip. */
[data-testid="stToolbar"], [data-testid="stDecoration"] {
    background: transparent !important;
}

@media (prefers-reduced-motion: reduce) {
    *, *::before, *::after {
        animation: none !important;
        transition: none !important;
    }
}
</style>
"""
# Appearance is session-persistent and can be changed from the sidebar.
st.session_state.setdefault("careerai_theme", "Soft Light")

LIGHT_THEME_CSS = """
<style>
:root { color-scheme: light; }
.stApp, [data-testid="stAppViewContainer"] { background: #eeece6 !important; color: #293142 !important; }
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] { background: transparent !important; }
[data-testid="stMain"] > div { background: #eeece6 !important; }
[data-testid="stSidebar"] { background: #e5e2da !important; border-right: 1px solid #d5d1c8 !important; }
[data-testid="stSidebar"] * { color: #303747; }
.stMarkdown, .stMarkdown p, .stMarkdown li, label, [data-testid="stCaptionContainer"] { color: #394354 !important; }
h1, h2, h3, h4, [data-testid="stMetricValue"] { color: #252d3d !important; }
[data-testid="stForm"], [data-testid="stMetric"], [data-testid="stExpander"],
[data-testid="stDataFrame"], [data-testid="stTable"] { background: #f7f5f0 !important; border-color: #d8d4cb !important; }
[data-testid="stTextInput"] input, [data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea, [data-testid="stSelectbox"] > div > div {
 background: #faf9f6 !important; color: #293142 !important; border-color: #cbc7bd !important;
}
[data-testid="stRadio"] label, [data-testid="stCheckbox"] label, [data-testid="stToggle"] label { color: #303747 !important; }
[data-testid="stSidebar"] [data-testid="stButton"] button { color: #303747 !important; }
[data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] { background: #5146a8 !important; color: #fff !important; }
[data-testid="stAlert"] { color: #293142 !important; }
</style>
"""

DARK_THEME_CSS = """
<style>
:root { color-scheme: dark; }
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] > div {
 background: #171b26 !important; color: #e6e8ef !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"] { background: #171b26 !important; }
[data-testid="stSidebar"] { background: #202636 !important; border-right: 1px solid #30394d !important; }
[data-testid="stSidebar"] * { color: #e1e5ef; }
.stMarkdown, .stMarkdown p, .stMarkdown li, label, [data-testid="stCaptionContainer"] { color: #c5ccda !important; }
h1, h2, h3, h4, [data-testid="stMetricValue"] { color: #f1f3f8 !important; }
[data-testid="stForm"], [data-testid="stMetric"], [data-testid="stExpander"],
[data-testid="stDataFrame"], [data-testid="stTable"] { background: #222a3a !important; border-color: #39445a !important; color: #e6e8ef !important; }
[data-testid="stTextInput"] input, [data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea, [data-testid="stSelectbox"] > div > div {
 background: #252e40 !important; color: #f1f3f8 !important; border-color: #46516a !important;
}
[data-testid="stRadio"] label, [data-testid="stCheckbox"] label, [data-testid="stToggle"] label { color: #e1e5ef !important; }
[data-testid="stSidebar"] [data-testid="stButton"] button { color: #e1e5ef !important; border-color: #3a455b !important; }
[data-testid="stSidebar"] [data-testid="stButton"] button[kind="primary"] { background: #5146a8 !important; color: #fff !important; }
[data-testid="stAlert"] { background: #293348 !important; color: #e6e8ef !important; }
/* Override fixed light cards in the dashboard and other HTML-rendered pages. */
.d-panel, .job-card, .metric-box, .ui-card, [data-testid="stForm"] { background: #222a3a !important; border-color: #39445a !important; color: #e6e8ef !important; }
.d-title, .d-row, .d-row-top, .metric-lbl, .metric-num, .metric-meta, .dash-h, .ui-card b { color: #f1f3f8 !important; }
.d-note, .dash-sub, .ui-card p { color: #aeb8ca !important; }
.d-ai { background: #302e4b !important; color: #e1dcff !important; border-color: #514b79 !important; }
.d-ai b, .job-card a { color: #c4b5fd !important; }
</style>
"""

st.markdown(CSS + (DARK_THEME_CSS if st.session_state["careerai_theme"] == "Dark" else LIGHT_THEME_CSS), unsafe_allow_html=True)

NAV = [
    ("Dashboard", "dashboard"),
    ("Assessment", "quiz"),
    ("Careers", "explore"),
    ("Mentors", "groups"),
    ("Skill Lab", "school"),
    ("Settings", "settings"),
]


def _select_auth_mode(mode: str) -> None:
    st.session_state["auth_mode"] = mode
    st.session_state["_scroll_auth"] = True


def auth_screen() -> None:
    st.session_state.setdefault("auth_mode", "Sign In")
    

    # Single-row aligned top bar
    h_left, h_mid, h_right = st.columns([2.2, 4.6, 2.4], vertical_alignment="center")
    h_left.markdown('<div class="brand-logo">✦ CareerAI</div>', unsafe_allow_html=True)
    h_mid.markdown(
        '<div class="top-links" style="justify-content:center;"><span>Features</span><span>How It Works</span></div>',
        unsafe_allow_html=True,
    )
    r1, r2 = h_right.columns(2, gap="small")
    if r1.button("Login", key="top_login_btn", use_container_width=True):
        _select_auth_mode("Sign In")
    if r2.button("Get Started", key="top_start_btn", type="primary", use_container_width=True):
        _select_auth_mode("Create Account")

    st.divider()

    # Centered hero & CTA buttons
    st.markdown(
        '<div class="hero-wrap">'
        '<div class="pill-badge">Built for Tech &amp; Career Aspirants</div>'
        '<h1 class="hero-h1">Discover Your Perfect<br>Career with AI</h1>'
        '<p class="hero-sub">Answer 15 questions. Get your personalised career roadmap in minutes.</p>'
        "</div>",
        unsafe_allow_html=True,
    )

    _, hb_start, hb_login, _ = st.columns([2.3, 1.85, 1.65, 2.3], gap="small", vertical_alignment="center")
    if hb_start.button("Start Free Assessment →", key="hero_start_btn", type="primary", use_container_width=True):
        _select_auth_mode("Create Account")
    if hb_login.button("Login", key="hero_login_btn", use_container_width=True):
        _select_auth_mode("Sign In")

    st.markdown(
        '<div class="hero-wrap" style="margin-top:6px;"><div class="social-proof">1,200+ students have found their path</div></div>'
        '<div class="showcase-box">'
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:14px;">'
        '<div class="float-chip">✓ Data Scientist Match<div class="chip-bar"><div></div></div></div>'
        '<div class="float-chip" style="animation-delay:1.2s;">📈 Interview Score: <span style="color:#4f46e5;">87%</span></div>'
        "</div>"
        '<div class="showcase-visual">'
        '<div class="holo-panel"><b>3 Roles</b><span>Top Fit Ranking</span></div>'
        '<div class="holo-panel"><b>15 Qs</b><span>Adaptive AI Interview</span></div>'
        '<div class="holo-panel"><b>5 Phases</b><span>Actionable Roadmap</span></div>'
        "</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sec-wrap">'
        '<div class="sec-title">Powered by Intelligence</div>'
        '<div class="sec-sub">Everything you need to navigate your career journey.</div>'
        '<div class="three-grid">'
        '<div class="ui-card"><div class="icon-sq">💬</div><b>AI Interview</b><p>Guided 15-question career interview tailored to your background, interests and goals.</p></div>'
        '<div class="ui-card"><div class="icon-sq">📈</div><b>AI Career Matching</b><p>Structured analysis evaluates your skills and academic profile to rank top tech roles.</p></div>'
        '<div class="ui-card"><div class="icon-sq">🎓</div><b>Mentors &amp; Skill Lab</b><p>Bridge skill gaps with structured roadmaps, curated courses and mentor guidance.</p></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="sec-wrap">'
        '<div class="sec-title">How It Works</div>'
        '<div class="sec-sub">Three simple steps from profile to personalised roadmap.</div>'
        '<div class="three-grid">'
        '<div class="ui-card"><div class="step-num">01</div><b>Tell us about you</b><p>Quick details on your stream, specialization, year and academic scores.</p></div>'
        '<div class="ui-card"><div class="step-num">02</div><b>Take the AI interview</b><p>15 targeted questions across skills, projects, strengths and goals.</p></div>'
        '<div class="ui-card"><div class="step-num">03</div><b>Get your roadmap</b><p>Top 3 careers with fit scores, skill gaps, courses and step-by-step phases.</p></div>'
        "</div></div>",
        unsafe_allow_html=True,
    )

    st.markdown('<div id="auth-section"></div>', unsafe_allow_html=True)
    if st.session_state.pop("_scroll_auth", False):
        components.html(
            """
            <script>
            const el = window.parent.document.getElementById("auth-section");
            if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
            </script>
            """,
            height=0,
        )

    _, mid, _ = st.columns([1, 1.35, 1])
    with mid:
        mode = st.radio(
            "Authentication mode",
            ["Sign In", "Create Account"],
            key="auth_mode",
            horizontal=True,
            label_visibility="collapsed",
        )

        if mode == "Sign In":
            with st.form("login"):
                st.markdown("### Sign In")
                email = st.text_input("Email", placeholder="you@example.com")
                pw = st.text_input("Password", type="password", placeholder="Enter your password")
                if st.form_submit_button("Sign In", type="primary", use_container_width=True):
                    user = db.login(email, pw)
                    if user:
                        st.session_state["user"] = user
                        st.rerun()
                    st.error("Invalid email or password.")
        else:
            account_type = st.radio(
                "Account type",
                ["User", "Admin"],
                horizontal=True,
                help="Choose Admin to view platform-wide user and assessment activity.",
            )
            with st.form("signup"):
                st.markdown("### Create Account")
                name = st.text_input("Full name", placeholder="Your full name")
                email = st.text_input("Email address", placeholder="you@example.com")
                pw = st.text_input("Password (min 6 characters)", type="password", placeholder="At least 6 characters")
                admin_code = ""
                if account_type == "Admin":
                    admin_code = st.text_input(
                        "Admin access code",
                        type="password",
                        placeholder="Default: ADMIN123",
                    )
                if st.form_submit_button("Create Account", type="primary", use_container_width=True):
                    ok, msg = db.register(
                        name, email, pw, account_type=account_type, admin_code=admin_code
                    )
                    if ok:
                        st.success(msg)
                        st.session_state["auth_mode"] = "Sign In"
                    else:
                        st.error(msg)

    st.markdown(
        '<div class="site-footer">'
        '<div class="brand-logo" style="font-size:0.95rem;">CareerAI</div>'
        "<div>Support · Mentors · Skill Lab · Admin</div>"
        "<div>© 2026 CareerAI Platform. All rights reserved.</div>"
        "</div>",
        unsafe_allow_html=True,
    )


def onboarding(user: dict) -> None:
    st.markdown("## Tell us about yourself")
    st.caption("This takes under a minute and helps us tailor your predictions.")
    with st.form("onboarding", enter_to_submit=False):
        a, b = st.columns(2, vertical_alignment="center")
        stream = a.selectbox("Stream", ["Engineering", "Science", "Commerce", "Arts", "Other"])
        spec = b.text_input("Specialization", placeholder="e.g. Computer Science")
        year = a.selectbox("Current year", ["1st", "2nd", "3rd", "4th", "Graduated"])
        cgpa = b.number_input("CGPA (out of 10)", 0.0, 10.0, 7.0, 0.1)
        tenth = a.number_input("10th marks (%)", 0.0, 100.0, 75.0)
        twelfth = b.number_input("12th marks (%)", 0.0, 100.0, 75.0)
        if st.form_submit_button("Save and continue", type="primary"):
            db.save_profile(user["id"], stream, spec.strip(), year, tenth, twelfth, cgpa)
            st.rerun()


def sidebar(user: dict) -> str:
    st.session_state.setdefault("page", "Dashboard")
    nav_items = list(NAV)
    if user.get("role") == "admin":
        nav_items.insert(1, ("Admin Panel", "admin_panel_settings"))
        nav_items.insert(-1, ("Activity", "history"))

    with st.sidebar:
        st.markdown("### CareerAI")
        st.caption("APPEARANCE")
        st.radio(
            "Choose theme",
            ["Soft Light", "Dark"],
            key="careerai_theme",
            horizontal=True,
            label_visibility="collapsed",
            format_func=lambda value: "☀️ Soft Light" if value == "Soft Light" else "🌙 Dark",
        )
        initial = html.escape(user["name"][:1].upper())
        st.markdown(
            f'<div class="avatar">{initial}</div><b>{html.escape(user["name"])}</b>',
            unsafe_allow_html=True,
        )
        st.caption(user["role"].title())
        for name, icon in nav_items:
            st.button(
                name,
                key=f"nav_{name}",
                icon=f":material/{icon}:",
                use_container_width=True,
                type="primary" if st.session_state["page"] == name else "secondary",
                on_click=st.session_state.__setitem__,
                args=("page", name),
            )
        st.markdown("---")
        if st.button("Log out", icon=":material/logout:", use_container_width=True):
            st.session_state.clear()
            st.rerun()
    return st.session_state["page"]


user = st.session_state.get("user")
if not user:
    auth_screen()
    st.stop()

if not db.get_profile(user["id"]):
    onboarding(user)
    st.stop()

page = sidebar(user)
if page == "Dashboard":
    pages_extra.show_dashboard(user)
elif page == "Admin Panel" and user.get("role") == "admin":
    pages_extra.show_admin_panel(user)
elif page == "Assessment":
    assessment.run(user)
elif page == "Careers":
    assessment.show_careers(user)
elif page == "Activity" and user.get("role") == "admin":
    pages_extra.show_activity(user)
elif page == "Skill Lab":
    pages_extra.show_skill_lab(user)
elif page == "Mentors":
    pages_extra.show_mentors(user)
elif page == "Settings":
    pages_extra.show_settings(user)
else:
    st.session_state["page"] = "Dashboard"
    pages_extra.show_dashboard(user)