"""CareerAI - entry point: SaaS landing, auth, onboarding and navigation shell."""
import html
import streamlit as st
import streamlit.components.v1 as components

import assessment
import db
import pages_extra
import theme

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
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(14px); }
    to { opacity: 1; transform: translateY(0); }
}
@keyframes floatSlow {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-6px); }
}
@keyframes iconPop {
    0% { transform: scale(0.75) rotate(-25deg); }
    65% { transform: scale(1.15) rotate(10deg); }
    100% { transform: scale(1) rotate(0deg); }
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

/* Animated right-corner theme toggle & hero CTA buttons */
[class*="st-key-landing_theme_toggle"] button,
[class*="st-key-hero_start_btn"] button,
[class*="st-key-hero_login_btn"] button {
    position: relative;
    overflow: hidden;
    transition:
        transform 0.26s cubic-bezier(0.34, 1.56, 0.64, 1),
        box-shadow 0.25s ease,
        border-color 0.25s ease,
        background 0.25s ease,
        color 0.25s ease !important;
}
[class*="st-key-landing_theme_toggle"] button {
    border-radius: 999px !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em;
}
[class*="st-key-hero_start_btn"] button,
[class*="st-key-hero_login_btn"] button {
    border-radius: 12px !important;
    padding-top: 0.65rem !important;
    padding-bottom: 0.65rem !important;
    font-weight: 600 !important;
}
[class*="st-key-landing_theme_toggle"] button::before,
[class*="st-key-hero_start_btn"] button::before {
    content: "";
    position: absolute;
    inset: 0;
    background: linear-gradient(
        120deg,
        transparent 20%,
        rgba(255, 255, 255, 0.28) 50%,
        transparent 80%
    );
    transform: translateX(-120%);
    transition: transform 0.55s ease;
    pointer-events: none;
}
[class*="st-key-landing_theme_toggle"] button:hover,
[class*="st-key-hero_login_btn"] button:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 10px 22px -6px rgba(99, 102, 241, 0.28) !important;
}
[class*="st-key-hero_start_btn"] button:hover {
    transform: translateY(-3px) scale(1.02);
    box-shadow: 0 14px 26px -6px rgba(79, 70, 229, 0.48) !important;
}
[class*="st-key-landing_theme_toggle"] button:hover::before,
[class*="st-key-hero_start_btn"] button:hover::before {
    transform: translateX(120%);
}
[class*="st-key-landing_theme_toggle"] button:active,
[class*="st-key-hero_start_btn"] button:active,
[class*="st-key-hero_login_btn"] button:active {
    transform: translateY(1px) scale(0.96);
}
[class*="st-key-landing_theme_toggle"] button p {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    animation: iconPop 0.38s cubic-bezier(0.34, 1.56, 0.64, 1);
}
[class*="st-key-hero_start_btn"] button p,
[class*="st-key-hero_login_btn"] button p {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: transform 0.24s cubic-bezier(0.34, 1.56, 0.64, 1);
}
[class*="st-key-hero_start_btn"] button:hover p {
    transform: translateX(3px);
}

/* Upgraded Sidebar Brand & Profile Card */
.sb-brand {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 1.15rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #4f46e5;
    padding: 4px 2px 14px;
}
.sb-brand-dot {
    font-size: 1.05rem;
}

.sb-profile-card {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px;
    border-radius: 14px;
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    margin-bottom: 18px;
    transition: border-color 0.2s ease, transform 0.2s ease;
}
.sb-profile-card:hover {
    border-color: #c7d2fe;
    transform: translateY(-1px);
}
.sb-avatar-wrap {
    position: relative;
    flex-shrink: 0;
}
.sb-avatar {
    width: 42px;
    height: 42px;
    border-radius: 50%;
    display: grid;
    place-items: center;
    font-weight: 700;
    font-size: 1rem;
    color: #ffffff;
    background: linear-gradient(135deg, #4f46e5, #818cf8);
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.35);
}
.sb-online-dot {
    position: absolute;
    bottom: 1px;
    right: 1px;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    background: #10b981;
    border: 2px solid #f8fafc;
}
.sb-profile-info {
    min-width: 0;
}
.sb-name {
    font-size: 0.92rem;
    font-weight: 700;
    color: #0f172a;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
}
.sb-role {
    display: inline-block;
    margin-top: 2px;
    padding: 1px 8px;
    font-size: 0.68rem;
    font-weight: 600;
    border-radius: 999px;
    background: #eef2ff;
    color: #4f46e5;
}

.sb-section-lbl {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    color: #94a3b8;
    padding: 0 8px 6px;
}

/* Left-aligned nav buttons */
[class*="st-key-nav_"] button {
    justify-content: flex-start !important;
    text-align: left !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 0.56rem 0.85rem !important;
    font-weight: 500 !important;
    background: transparent !important;
    color: #334155 !important;
    transition: all 0.2s ease !important;
}
[class*="st-key-nav_"] button:hover {
    background: #eef2ff !important;
    color: #4f46e5 !important;
    transform: translateX(3px);
}
[class*="st-key-nav_"] button[kind="primary"] {
    background: rgba(79, 70, 229, 0.12) !important;
    border-left: 3px solid #6366f1 !important;
    color: #4f46e5 !important;
    font-weight: 600 !important;
    box-shadow: 0 4px 14px rgba(79, 70, 229, 0.12) !important;
}

.sb-divider {
    height: 1px;
    background: #e2e8f0;
    margin: 18px 0 12px;
}

/* Logout button */
[class*="st-key-sb_logout_btn"] button {
    justify-content: flex-start !important;
    border-radius: 10px !important;
    border: 1px solid #e2e8f0 !important;
    background: transparent !important;
    color: #64748b !important;
    transition: all 0.2s ease !important;
}
[class*="st-key-sb_logout_btn"] button:hover {
    border-color: rgba(239, 68, 68, 0.4) !important;
    background: rgba(239, 68, 68, 0.08) !important;
    color: #ef4444 !important;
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

DARK_LANDING_OVERRIDE_CSS = """
<style>
:root { color-scheme: dark; }

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"],
[data-testid="stBottom"],
[data-testid="stBottomBlockContainer"],
header[data-testid="stHeader"] {
    background: #090b10 !important;
    color: #f3f4f6 !important;
}

/* Dark mode sidebar card overrides */
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div {
    background: #0d1018 !important;
    border-right: 1px solid #1f2433 !important;
}
.sb-brand {
    color: #818cf8 !important;
}
.sb-profile-card {
    background: #141926 !important;
    border-color: #252c40 !important;
}
.sb-online-dot {
    border-color: #141926 !important;
}
.sb-name {
    color: #f9fafb !important;
}
.sb-role {
    background: rgba(99, 102, 241, 0.18) !important;
    color: #c7d2fe !important;
}
.sb-divider {
    background: #1f2433 !important;
}
[class*="st-key-nav_"] button {
    color: #9ca3af !important;
}
[class*="st-key-nav_"] button:hover {
    background: #171c2b !important;
    color: #f9fafb !important;
}
[class*="st-key-nav_"] button[kind="primary"] {
    background: rgba(99, 102, 241, 0.18) !important;
    border-left: 3px solid #818cf8 !important;
    color: #ffffff !important;
    box-shadow: 0 4px 16px rgba(99, 102, 241, 0.2) !important;
}
[class*="st-key-sb_logout_btn"] button {
    border-color: #252c40 !important;
    color: #9ca3af !important;
}

/* Chat bubbles & disabled chat input contrast in dark mode */
[data-testid="stChatMessage"] {
    background: #141926 !important;
    border: 1px solid #283147 !important;
    border-radius: 14px !important;
}
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] span,
[data-testid="stChatMessage"] div,
[data-testid="stChatMessage"] li {
    color: #f3f4f6 !important;
}
[data-testid="stChatInput"],
[data-testid="stChatInput"] > div,
[data-testid="stChatInput"] textarea,
[data-testid="stChatInput"] textarea:disabled {
    background: #141926 !important;
    background-color: #141926 !important;
    color: #e5e7eb !important;
    border-color: #2c354d !important;
}
[data-testid="stChatInput"] textarea::placeholder,
[data-testid="stChatInput"] textarea:disabled::placeholder {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1 !important;
}

.brand-logo {
    color: #818cf8 !important;
}
.top-links,
.hero-sub,
.social-proof,
.sec-sub,
.ui-card p,
.site-footer {
    color: #9ca3af !important;
}
.hero-h1,
.sec-title,
.ui-card b,
label,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown h4,
.stApp p,
.stApp span,
.stApp li {
    color: #f9fafb !important;
}
.pill-badge {
    background: rgba(99, 102, 241, 0.16) !important;
    color: #c7d2fe !important;
    border-color: rgba(129, 140, 248, 0.35) !important;
}
.sec-wrap,
.site-footer {
    border-top-color: #1f2433 !important;
}
.ui-card {
    background: #111520 !important;
    border-color: #23293b !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.45) !important;
}
.ui-card:hover {
    border-color: #818cf8 !important;
}
.icon-sq {
    background: rgba(99, 102, 241, 0.18) !important;
    color: #a5b4fc !important;
}
.step-num {
    color: #818cf8 !important;
}
.showcase-box {
    background: linear-gradient(135deg, #060a12 0%, #0d1b2a 55%, #111827 100%) !important;
    border-color: rgba(148, 163, 184, 0.2) !important;
    box-shadow: 0 24px 50px rgba(0, 0, 0, 0.7) !important;
}
.float-chip {
    background: #131826 !important;
    color: #f9fafb !important;
    border-color: #2c344a !important;
}
.chip-bar {
    background: #23293b !important;
}

[data-testid="stForm"] {
    background: #111520 !important;
    border-color: #23293b !important;
    box-shadow: 0 18px 40px rgba(0, 0, 0, 0.55) !important;
}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stSelectbox"] > div > div {
    background-color: #171c2b !important;
    color: #f9fafb !important;
    border-color: #2e374f !important;
}
[data-testid="stTextInput"] input::placeholder {
    color: #6b7280 !important;
}
div[data-testid="stRadio"]:has(input[aria-label="Sign In"]) > div[role="radiogroup"] {
    background: #161b29 !important;
    border-color: #283046 !important;
}
div[data-testid="stRadio"] label,
div[data-testid="stRadio"] span {
    color: #e5e7eb !important;
}
div.stButton > button[kind="secondary"] {
    background: #141926 !important;
    color: #f3f4f6 !important;
    border-color: #2d364d !important;
}
div.stButton > button[kind="secondary"]:hover {
    background: #1d2438 !important;
    border-color: #818cf8 !important;
    color: #ffffff !important;
}
</style>
"""

st.session_state.setdefault("careerai_theme", "Soft Light")
st.markdown(CSS, unsafe_allow_html=True)
theme.apply(st.session_state["careerai_theme"])  # must come after base CSS
if st.session_state["careerai_theme"] == "Dark":
    st.markdown(DARK_LANDING_OVERRIDE_CSS, unsafe_allow_html=True)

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


def _toggle_landing_theme() -> None:
    current = st.session_state.get("careerai_theme", "Soft Light")
    st.session_state["careerai_theme"] = "Dark" if current != "Dark" else "Soft Light"
    st.session_state["_theme_just_toggled"] = True


def auth_screen() -> None:
    st.session_state.setdefault("auth_mode", "Sign In")
    is_dark = st.session_state.get("careerai_theme") == "Dark"
    just_toggled = st.session_state.pop("_theme_just_toggled", False)
    toggle_label = ("☀️ Light" if is_dark else "🌙 Dark") + ("\u200b" if just_toggled else "")

    # Single-row aligned top bar with right-most animated theme button
    h_left, h_mid, h_right = st.columns([2.2, 4.6, 2.4], vertical_alignment="center")
    h_left.markdown('<div class="brand-logo">✦ CareerAI</div>', unsafe_allow_html=True)
    h_mid.markdown(
        '<div class="top-links" style="justify-content:center;"><span>Features</span><span>How It Works</span></div>',
        unsafe_allow_html=True,
    )
    with h_right:
        _, btn_col = st.columns([0.55, 1.45])
        with btn_col:
            st.button(
                toggle_label,
                key="landing_theme_toggle",
                on_click=_toggle_landing_theme,
                use_container_width=True,
            )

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
        # Brand header
        st.markdown(
            '<div class="sb-brand"><span class="sb-brand-dot">✦</span> CareerAI</div>',
            unsafe_allow_html=True,
        )

        # Horizontal Profile Card
        initial = html.escape(user["name"][:1].upper())
        safe_name = html.escape(user["name"].title())
        safe_role = html.escape(user["role"].title())
        st.markdown(
            f"""
            <div class="sb-profile-card">
                <div class="sb-avatar-wrap">
                    <div class="sb-avatar">{initial}</div>
                    <span class="sb-online-dot"></span>
                </div>
                <div class="sb-profile-info">
                    <div class="sb-name">{safe_name}</div>
                    <div class="sb-role">{safe_role}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<div class="sb-section-lbl">WORKSPACE</div>', unsafe_allow_html=True)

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

        st.markdown('<div class="sb-divider"></div>', unsafe_allow_html=True)
        if st.button("Log out", key="sb_logout_btn", icon=":material/logout:", use_container_width=True):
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