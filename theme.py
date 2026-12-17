"""One design system for both modes. Every colour comes from the tokens below,
so switching Soft Light <-> Dark changes the whole app consistently."""
import streamlit as st

LIGHT = """--scheme:light;--bg:#f5f6fb;--sidebar:#ffffff;--surface:#ffffff;--surface-2:#f1f3fa;
--border:#dde1ee;--text:#1a2036;--muted:#5f6a8a;--primary:#5b5bd6;--primary-2:#8b5cf6;
--primary-soft:rgba(91,91,214,.10);--primary-text:#4338ca;--glow:rgba(99,102,241,.14);
--shadow:0 1px 2px rgba(20,25,50,.05),0 10px 26px -14px rgba(20,25,50,.14);--track:#e6e9f5;"""

DARK = """--scheme:dark;--bg:#0e1120;--sidebar:#141830;--surface:#171b2e;--surface-2:#1e2340;
--border:#2a3154;--text:#e9ecf8;--muted:#9aa4c7;--primary:#7c7cf2;--primary-2:#a78bfa;
--primary-soft:rgba(124,124,242,.16);--primary-text:#c7c9ff;--glow:rgba(124,124,242,.18);
--shadow:0 1px 2px rgba(0,0,0,.3),0 12px 30px -14px rgba(0,0,0,.65);--track:#262c4d;"""

RULES = """
.stApp { color-scheme: var(--scheme); background-color: var(--bg) !important; color: var(--text);
  background-image: radial-gradient(ellipse 70% 45% at 50% -8%, var(--glow), transparent) !important; }
.stApp [data-testid="stAppViewContainer"], .stApp [data-testid="stMain"], .stApp [data-testid="stMain"] > div,
.stApp [data-testid="stMainBlockContainer"], .stApp [data-testid="stAppViewBlockContainer"],
.stApp [data-testid="stHeader"], .stApp section.main { background: transparent !important; }
.stApp [data-testid="stBottom"], .stApp [data-testid="stBottom"] > div,
.stApp [data-testid="stBottomBlockContainer"] { background: var(--bg) !important; }
.stApp [data-testid="stHeader"] * { color: var(--muted) !important; }
.stApp [data-testid="stSidebar"], .stApp [data-testid="stSidebar"] > div, .stApp [data-testid="stSidebarContent"] {
  background: var(--sidebar) !important; }
.stApp [data-testid="stSidebar"] { border-right: 1px solid var(--border) !important; }
.stApp hr { border-color: var(--border) !important; }

/* text */
.stApp [data-testid="stMarkdownContainer"] :is(p,li,h1,h2,h3,h4,h5,h6,strong,b,em,td,th):not(.showcase-box *),
.stApp [data-testid="stWidgetLabel"] *, .stApp label, .stApp [data-testid="stMetricValue"] *,
.stApp [data-testid="stRadio"] label *, .stApp [data-testid="stCheckbox"] label * { color: var(--text) !important; }
.stApp [data-testid="stCaptionContainer"], .stApp [data-testid="stCaptionContainer"] *,
.stApp [data-testid="stMetricLabel"] * { color: var(--muted) !important; }

/* cards */
.stApp [data-testid="stForm"], .stApp [data-testid="stMetric"], .stApp [data-testid="stExpander"] details,
.stApp [data-testid="stChatMessage"], .stApp .ui-card, .stApp .d-panel, .stApp .job-card, .stApp .metric-box {
  background: var(--surface) !important; border: 1px solid var(--border) !important;
  border-radius: 14px !important; box-shadow: var(--shadow) !important;
  transition: background-color .25s, border-color .25s, transform .2s; }
.stApp [data-testid="stVerticalBlockBorderWrapper"] { border-color: var(--border) !important; }
.stApp [data-testid="stMetric"]:hover, .stApp .ui-card:hover, .stApp .job-card:hover { border-color: var(--primary) !important; }
.stApp [data-testid="stExpander"] summary * { color: var(--text) !important; }
.stApp .pill-badge { background: var(--primary-soft) !important; color: var(--primary-text) !important; border-color: var(--border) !important; }
.stApp .icon-sq { background: var(--primary-soft) !important; color: var(--primary-text) !important; }
.stApp .sec-wrap, .stApp .site-footer { border-color: var(--border) !important; }

/* custom html blocks (landing + dashboard) */
.stApp .hero-h1, .stApp .sec-title, .stApp .ui-card b, .stApp .d-title, .stApp .dash-h,
.stApp .metric-num, .stApp .d-row-top, .stApp .job-card b { color: var(--text) !important; }
.stApp .hero-sub, .stApp .sec-sub, .stApp .ui-card p, .stApp .d-note, .stApp .dash-sub, .stApp .metric-lbl,
.stApp .metric-meta, .stApp .social-proof, .stApp .top-links, .stApp .site-footer { color: var(--muted) !important; }
.stApp .brand-logo, .stApp .step-num, .stApp .job-card a, .stApp .d-ai b { color: var(--primary-text) !important; }
.stApp .d-ai { background: var(--primary-soft) !important; color: var(--text) !important; border-color: var(--border) !important; }
.stApp .d-act { border-color: var(--primary) !important; }
.stApp .job-card { background: var(--surface-2) !important; }
.stApp .bar-bg { background: var(--track) !important; }

/* inputs */
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"], .stApp [data-baseweb="textarea"],
.stApp [data-baseweb="select"] > div { background: var(--surface-2) !important; border: 1px solid var(--border) !important;
  border-radius: 10px !important; }
.stApp [data-baseweb="input"]:focus-within, .stApp [data-baseweb="textarea"]:focus-within,
.stApp [data-baseweb="select"] > div:focus-within { border-color: var(--primary) !important;
  box-shadow: 0 0 0 3px var(--primary-soft) !important; }
html body .stApp input, html body .stApp textarea { background: transparent !important; color: var(--text) !important;
  -webkit-text-fill-color: var(--text) !important; }
.stApp ::placeholder { color: var(--muted) !important; -webkit-text-fill-color: var(--muted) !important; opacity: 1; }
.stApp [data-baseweb="select"] * { color: var(--text) !important; }
.stApp [data-testid="stNumberInput"] button { background: transparent !important; color: var(--text) !important; }
[data-baseweb="popover"] [data-baseweb="menu"], [data-baseweb="popover"] ul { background: var(--surface) !important; }
[data-baseweb="popover"] li { color: var(--text) !important; }
[data-baseweb="popover"] li:hover { background: var(--primary-soft) !important; }

/* buttons */
html body .stApp button[kind^="secondary"], html body .stApp [data-testid="stDownloadButton"] button, html body .stApp [data-testid="stLinkButton"] a {
  background: var(--surface) !important; border: 1px solid var(--border) !important; border-radius: 10px !important;
  font-weight: 500 !important; transition: all .2s; }
html body .stApp button[kind^="secondary"] *, html body .stApp [data-testid="stDownloadButton"] button *,
html body .stApp [data-testid="stLinkButton"] a * { color: var(--text) !important; }
html body .stApp button[kind^="secondary"]:hover, html body .stApp [data-testid="stDownloadButton"] button:hover {
  border-color: var(--primary) !important; background: var(--primary-soft) !important; }
html body .stApp button[kind^="primary"] { background: linear-gradient(135deg, var(--primary), var(--primary-2)) !important;
  border: none !important; border-radius: 10px !important; font-weight: 600 !important;
  box-shadow: 0 8px 18px -8px var(--primary) !important; transition: transform .2s, box-shadow .2s, filter .2s; }
html body .stApp button[kind^="primary"] * { color: #ffffff !important; }
html body .stApp button[kind^="primary"]:hover { transform: translateY(-1px); filter: brightness(1.08); }

/* sidebar navigation */
.stApp [class*="st-key-nav_"] .stButton > button[kind^="secondary"] { background: transparent !important;
  border: 1px solid transparent !important; box-shadow: none !important; justify-content: flex-start; }
.stApp [class*="st-key-nav_"] .stButton > button[kind^="secondary"] * { color: var(--muted) !important; }
.stApp [class*="st-key-nav_"] .stButton > button[kind^="secondary"]:hover { background: var(--primary-soft) !important; transform: translateX(3px); }
.stApp [class*="st-key-nav_"] .stButton > button[kind^="secondary"]:hover * { color: var(--primary-text) !important; }
.stApp [class*="st-key-nav_"] .stButton > button[kind^="primary"] { background: var(--primary-soft) !important;
  border: 1px solid var(--border) !important; border-left: 3px solid var(--primary) !important;
  box-shadow: none !important; justify-content: flex-start; transform: none; filter: none; }
.stApp [class*="st-key-nav_"] .stButton > button[kind^="primary"] * { color: var(--primary-text) !important; font-weight: 600; }

/* appearance switch */
.stApp [data-testid="stSidebar"] [data-testid="stRadio"] [role="radiogroup"] { background: var(--surface-2);
  border: 1px solid var(--border); border-radius: 12px; padding: 4px; gap: 4px; }
.stApp [data-testid="stSidebar"] [data-testid="stRadio"] label { flex: 1; justify-content: center; border-radius: 9px; padding: 4px 8px; }
.stApp [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) { background: var(--primary-soft); box-shadow: inset 0 0 0 1px var(--primary); }

/* chat, alerts, progress, tabs */
.stApp [data-testid="stChatInput"], .stApp [data-testid="stChatInput"] > div { background: var(--surface) !important;
  border-color: var(--border) !important; border-radius: 14px !important; }
.stApp [data-testid="stChatMessage"] * { color: var(--text) !important; }
.stApp [data-testid="stAlert"] { border: 1px solid var(--border) !important; border-radius: 12px !important;
  background: var(--primary-soft) !important; }
.stApp [data-testid="stAlert"] * { color: var(--text) !important; }
.stApp [data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]) { background: rgba(34,197,94,.15) !important; }
.stApp [data-testid="stAlert"]:has([data-testid="stAlertContentError"]) { background: rgba(239,68,68,.15) !important; }
.stApp [data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]) { background: rgba(245,158,11,.16) !important; }
.stApp [data-baseweb="progress-bar"] > div:first-child { background: var(--track) !important; }
.stApp [data-baseweb="tab"] * { color: var(--muted) !important; }
.stApp [data-baseweb="tab"][aria-selected="true"] * { color: var(--primary-text) !important; }
.stApp ::-webkit-scrollbar { width: 10px; height: 10px; }
.stApp ::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }

/* ---- fixes: headings, pills, progress bars ---- */
.stApp [data-testid="stMarkdownContainer"] { color: var(--text) !important; }
html body .stApp :is(h1,h2,h3,h4,h5,h6), html body .stApp [data-testid^="stHeading"] *,
html body .stApp [data-testid="stSidebar"] :is(h1,h2,h3,h4,h5,h6) {
  color: var(--text) !important; -webkit-text-fill-color: var(--text) !important; }
.stApp .pill, .stApp .phase { color: var(--text) !important; }
.stApp .phase small { color: var(--primary-text) !important; }
.stApp [data-baseweb="progress-bar"] div { background: var(--track) !important; border-radius: 999px; }
.stApp [data-baseweb="progress-bar"] div:not(:has(div)) {
  background: linear-gradient(90deg, var(--primary), var(--primary-2)) !important; }

/* ---- fixes: form controls, checkboxes, radios, progress ---- */
html body .stApp :is([data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stTextArea"],[data-testid="stSelectbox"]) [data-baseweb],
html body .stApp :is([data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stTextArea"],[data-testid="stSelectbox"]) [data-baseweb] div {
  background-color: var(--surface-2) !important; }
html body .stApp [data-testid="stSelectbox"] > div > div { background-color: var(--surface-2) !important; border-color: var(--border) !important; }
html body .stApp [data-baseweb="select"] svg { fill: var(--muted) !important; }
html body .stApp [data-testid="stTextInput"] [data-baseweb] svg { color: var(--muted) !important; fill: var(--muted) !important; }
html body .stApp [data-baseweb="checkbox"] > span:first-of-type {
  background: var(--surface-2) !important; border: 1.5px solid var(--border) !important; }
html body .stApp [data-baseweb="checkbox"]:has(input:checked) > span:first-of-type {
  background: var(--primary) !important; border-color: var(--primary) !important; }
html body .stApp [data-baseweb="radio"] > div:first-child { background: var(--surface-2) !important; border-color: var(--border) !important; }
html body .stApp [data-baseweb="radio"]:has(input:checked) > div:first-child { background: var(--primary) !important; border-color: var(--primary) !important; }
.stApp [data-testid="stProgress"] div:not(:has(p)) { background: var(--track) !important; border-radius: 999px; }
.stApp [data-testid="stProgress"] div:not(:has(p)):not(:has(div)) {
  background: linear-gradient(90deg, var(--primary), var(--primary-2)) !important; }

/* ---- structure-independent form control styling ---- */
html body .stApp :is([data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stTextArea"],
  [data-testid="stSelectbox"],[data-testid="stDateInput"],[data-testid="stMultiSelect"]) :is(div,section):has(:is(input,textarea)) {
  background-color: var(--surface-2) !important; border-color: var(--border) !important; color: var(--text) !important; }
html body .stApp :is([data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stTextArea"],
  [data-testid="stSelectbox"],[data-testid="stMultiSelect"]) :is(input,textarea) {
  background-color: transparent !important; color: var(--text) !important; -webkit-text-fill-color: var(--text) !important; }
html body .stApp :is([data-testid="stTextInput"],[data-testid="stNumberInput"],[data-testid="stSelectbox"]) button {
  background: transparent !important; color: var(--muted) !important; }
html body .stApp [data-testid="stCheckbox"] label > :is(span,div):not(:has(p)),
html body .stApp [data-testid="stRadio"] label > :is(span,div):not(:has(p)) {
  background-color: var(--surface-2) !important; border: 1.5px solid var(--border) !important; }
html body .stApp [data-testid="stCheckbox"] label:has(input:checked) > :is(span,div):not(:has(p)),
html body .stApp [data-testid="stRadio"] label:has(input:checked) > :is(span,div):not(:has(p)) {
  background-color: var(--primary) !important; border-color: var(--primary) !important; }
"""


def apply(mode: str | None = None) -> None:
    """Inject the design tokens for the chosen mode, then the shared rules."""
    tokens = DARK if "dark" in str(mode).lower() else LIGHT
    st.markdown(f"<style>.stApp{{{tokens}}}{RULES}</style>", unsafe_allow_html=True)