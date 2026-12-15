"""Animations and extra features for CareerPath AI."""
import html

import streamlit as st

CSS = """
<style>
.stApp {
    background-image:
        radial-gradient(circle at 20% 20%, rgba(124,58,237,.22), transparent 40%),
        radial-gradient(circle at 80% 30%, rgba(6,182,212,.18), transparent 40%),
        radial-gradient(circle at 50% 90%, rgba(236,72,153,.14), transparent 45%) !important;
    background-size: 160% 160%;
    animation: aurora 16s ease-in-out infinite alternate;
}
@keyframes aurora { from { background-position: 0% 0%; } to { background-position: 100% 100%; } }

@keyframes shine { to { background-position: 300% center; } }

.hero { text-align: center; font-size: 1.5rem; font-weight: 700; margin: 8px 0 18px; }
.words { height: 2.4rem; line-height: 2.4rem; overflow: hidden; color: #67e8f9; }
.words div { animation: roll 10s cubic-bezier(.7,0,.2,1) infinite; }
.words span { display: block; height: 2.4rem; }
@keyframes roll {
    0%, 18% { transform: translateY(0); }
    25%, 43% { transform: translateY(-2.4rem); }
    50%, 68% { transform: translateY(-4.8rem); }
    75%, 93% { transform: translateY(-7.2rem); }
    100% { transform: translateY(-9.6rem); }
}

@property --p { syntax: '<number>'; inherits: false; initial-value: 0; }
.rings { display: flex; flex-wrap: wrap; justify-content: space-around; gap: 20px; margin: 12px 0 22px; }
.ring-item { text-align: center; max-width: 190px; }
.ring {
    --p: var(--target);
    width: 130px; height: 130px; margin: 0 auto 8px; border-radius: 50%;
    display: grid; place-items: center;
    background:
        radial-gradient(closest-side, #111622 78%, transparent 80%),
        conic-gradient(#22d3ee, #a78bfa calc(var(--p) * 1%), #1c2434 0);
    animation: sweep 1.6s ease-out;
    font-size: 1.5rem; font-weight: 700;
}
@keyframes sweep { from { --p: 0; } to { --p: var(--target); } }

div.stButton > button[kind="primary"] {
    background: linear-gradient(90deg, #7c3aed, #0891b2, #7c3aed) !important;
    background-size: 200% auto !important;
    animation: shine 4s linear infinite;
}

.profile { text-align: center; padding: 22px 12px; border-radius: 18px; margin-bottom: 10px;
    background: linear-gradient(160deg, rgba(124,58,237,.28), rgba(8,145,178,.18));
    border: 1px solid rgba(167,139,250,.35); }
.avatar { width: 68px; height: 68px; margin: 0 auto 10px; border-radius: 50%;
    display: grid; place-items: center; font-size: 1.5rem; font-weight: 700; color: #fff;
    background: linear-gradient(135deg, #7c3aed, #06b6d4);
    box-shadow: 0 0 0 4px rgba(167,139,250,.25); }
.pname { font-size: 1.1rem; font-weight: 700; color: #f8fafc; }
.pmail { font-size: .8rem; color: #a5b4c8; overflow-wrap: anywhere; }
.st-key-logout button { border-radius: 999px; border: 1px solid rgba(248,113,113,.45);
    color: #fca5a5; background: transparent; transition: background .2s, color .2s; }
.st-key-logout button:hover { background: #dc2626; border-color: #dc2626; color: #fff; }

@media (prefers-reduced-motion: reduce) {
    *, *::before { animation: none !important; transition: none !important; }
}
</style>
"""


def inject_effects() -> None:
    st.markdown(CSS, unsafe_allow_html=True)


def hero() -> None:
    roles = ["Data Scientist", "Backend Developer", "AI Engineer", "Product Manager"]
    spans = "".join(f"<span>{r}</span>" for r in roles + roles[:1])
    st.markdown(
        f'<div class="hero">Your future as a<div class="words"><div>{spans}</div></div></div>',
        unsafe_allow_html=True,
    )


def score_rings(report) -> None:
    items = ""
    for role in report.top_roles:
        pct = min(max(role.match_percentage, 0), 100)
        items += (
            f'<div class="ring-item"><div class="ring" style="--target:{pct}">{pct}%</div>'
            f"{html.escape(role.role_title)}</div>"
        )
    st.markdown(f'<div class="rings">{items}</div>', unsafe_allow_html=True)


def skill_tracker(report) -> None:
    """Tick off missing skills and watch readiness grow."""
    if not report.top_roles:
        return
    st.markdown("### 🚀 Skill Quest")
    titles = [r.role_title for r in report.top_roles]
    choice = st.selectbox("Pick your dream role", titles)
    role = report.top_roles[titles.index(choice)]
    skills = list(dict.fromkeys(role.missing_skills))
    if not skills:
        st.success("No skill gaps listed for this role.")
        return

    done = sum([st.checkbox(f"I've learned {s}", key=f"quest_{choice}_{s}") for s in skills])
    ratio = done / len(skills)
    badge = "🏆 Job ready" if ratio == 1 else "🔥 Rising star" if ratio >= 0.5 else "🌱 Explorer"
    st.progress(ratio, text=f"{badge}: {done} of {len(skills)} skills")

    flag = f"celebrated_{choice}"
    if ratio == 1 and not st.session_state.get(flag):
        st.balloons()
    st.session_state[flag] = ratio == 1


def profile_card(name: str, email: str) -> None:
    initials = "".join(w[0] for w in name.split()[:2]).upper()
    st.markdown(
        f'<div class="profile"><div class="avatar">{html.escape(initials)}</div>'
        f'<div class="pname">{html.escape(name)}</div>'
        f'<div class="pmail">{html.escape(email)}</div></div>',
        unsafe_allow_html=True,
    )
