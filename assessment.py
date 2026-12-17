"""15-question interview, Gemini analysis and the Careers results page."""
import html
import os

import streamlit as st

import ai
import db

QUESTIONS = [
    "Which programming languages or tools are you comfortable with?",
    "Tell me about a project you built or worked on. What did you do?",
    "Which subjects or topics do you enjoy studying the most?",
    "Do you prefer building things, analyzing data, or designing experiences? Why?",
    "Have you done any internships, certifications or online courses?",
    "How do you usually approach a problem you have never seen before?",
    "Do you like working alone or in a team? Give an example.",
    "Which tech areas excite you most (AI, web, cloud, security, mobile, etc.)?",
    "What kind of company would you like to work for (startup, MNC, government, own venture)?",
    "How comfortable are you with maths and statistics?",
    "How do you feel about presenting your ideas and communicating with others?",
    "What are your biggest strengths?",
    "What skills do you feel you are missing right now?",
    "Where do you see yourself in five years?",
    "Is there anything else we should know, like location, salary or work-life preferences?",
]

CSS = """
<style>
.pill { display: inline-block; margin: 0 6px 6px 0; padding: 5px 12px; border-radius: 8px;
    font-size: .82rem; font-weight: 500; color: inherit; }
.pill.ok { background: rgba(34,197,94,.14); border: 1px solid rgba(22,163,74,.55); }
.pill.gap { background: rgba(245,158,11,.16); border: 1px solid rgba(217,119,6,.55); }
.phase { background: rgba(99,102,241,.08); border: 1px solid rgba(99,102,241,.25);
    border-left: 4px solid #4f46e5; border-radius: 10px; padding: 12px 14px;
    margin-bottom: 8px; font-size: .92rem; color: inherit; }
.phase small { color: #4f46e5; font-weight: 700; letter-spacing: .05em; display: block; margin-bottom: 2px; }
</style>
"""


def _pills(items: list[str], kind: str) -> str:
    return "".join(f'<span class="pill {kind}">{html.escape(i)}</span>' for i in items)


def _go(page: str) -> None:
    st.session_state["page"] = page


def _get_key() -> str:
    """Look for the Gemini key in env vars, then .streamlit/secrets.toml, then this session."""
    try:
        secret = st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        secret = ""
    return os.getenv("GEMINI_API_KEY") or secret or st.session_state.get("gemini_key", "")


def run(user: dict) -> None:
    st.markdown("## Career Assessment")
    st.caption("Answer 15 short questions. Be specific, since better answers give better matches.")
    state = st.session_state.setdefault("asm", {"answers": []})
    answers = state["answers"]
    total = len(QUESTIONS)

    st.progress(len(answers) / total, text=f"{len(answers)} of {total} answered")
    for question, answer in zip(QUESTIONS, answers):
        st.chat_message("assistant").write(question)
        st.chat_message("user").write(answer)

    if len(answers) < total:
        st.chat_message("assistant").write(QUESTIONS[len(answers)])
        reply = st.chat_input("Type your answer…")
        if reply and reply.strip():
            answers.append(reply.strip())
            st.rerun()
        return

    st.success("Interview complete!")
    key = _get_key()
    if not key:
        key = st.text_input("Gemini API key", type="password", help="Free key from Google AI Studio.")
        st.session_state["gemini_key"] = key

    left, right = st.columns([1, 1])
    if left.button("Generate my career report", type="primary", disabled=not key):
        with st.spinner("Analyzing your answers…"):
            try:
                profile = db.get_profile(user["id"])
                report = ai.analyze(key, profile, list(zip(QUESTIONS, answers)))
                db.save_report(user["id"], answers, report.model_dump_json())
            except Exception as exc:
                st.error(f"Gemini request failed: {exc}")
                return
        st.session_state.pop("asm")
        st.session_state["page"] = "Careers"
        st.rerun()
    if right.button("Start over"):
        st.session_state.pop("asm")
        st.rerun()


def show_careers(user: dict) -> None:
    st.markdown("## Your Career Matches")
    report = db.latest_report(user["id"])
    if not report:
        st.info("You have not taken the assessment yet.")
        st.button("Take assessment", type="primary", on_click=_go, args=("Assessment",))
        return

    st.markdown(CSS, unsafe_allow_html=True)
    st.caption(f"Based on your assessment on {report['created_at']}")
    st.markdown("**Detected skills**")
    st.markdown(_pills(report["skills"], "ok"), unsafe_allow_html=True)

    for i, career in enumerate(report["careers"], start=1):
        with st.container(border=True):
            top, score = st.columns([4, 1])
            top.markdown(f"### {i}. {career['title']}")
            score.metric("Fit", f"{career['fit_score']}%")
            st.progress(min(max(career["fit_score"], 0), 100) / 100)
            st.write(career["summary"])
            a, b = st.columns(2)
            a.metric("Fresher salary", career["salary_range"])
            b.metric("Market demand", career["market_demand"])
            st.markdown("**Skills you have**")
            st.markdown(_pills(career["matched_skills"], "ok"), unsafe_allow_html=True)
            st.markdown("**Skills to build**")
            st.markdown(_pills(career["skill_gaps"], "gap"), unsafe_allow_html=True)
            st.markdown("**Roadmap**")
            for n, step in enumerate(career["roadmap"], start=1):
                st.markdown(
                    f'<div class="phase"><small>PHASE {n}</small>{html.escape(step)}</div>',
                    unsafe_allow_html=True,
                )
            st.markdown("**Suggested courses**")
            st.markdown(_pills(career["courses"], "ok"), unsafe_allow_html=True)