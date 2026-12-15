"""Remaining pages and Admin activity console for CareerAI."""
import html
import streamlit as st
import db


def _go(page: str) -> None:
    st.session_state["page"] = page


def show_dashboard(user: dict) -> None:
    st.markdown(f"## Welcome back, {html.escape(user['name'].split()[0])}")
    st.caption(f"Role: {user['role'].title()} · Track your career readiness and next steps.")

    profile = db.get_profile(user["id"])
    report = db.latest_report(user["id"])

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Current CGPA", f"{profile['cgpa']}" if profile and profile.get("cgpa") is not None else "N/A")
    top_career = report["careers"][0] if report and report.get("careers") else None
    c2.metric("Top Career Fit", f"{top_career['fit_score']}%" if top_career else "—")
    c3.metric("Detected Skills", str(len(report["skills"])) if report else "0")
    c4.metric("Account Role", user["role"].title())

    st.markdown("### Quick Actions")
    b1, b2, b3 = st.columns(3)
    b1.button("Start / Resume Assessment", type="primary", use_container_width=True, on_click=_go, args=("Assessment",))
    b2.button("View Career Matches", use_container_width=True, on_click=_go, args=("Careers",))
    b3.button("Practice Skill Gaps", use_container_width=True, on_click=_go, args=("Skill Lab",))

    if top_career:
        with st.container(border=True):
            st.markdown(f"### Recommended Focus: {html.escape(top_career['title'])}")
            st.write(top_career["summary"])
            st.markdown("**Next Roadmap Steps**")
            for idx, step in enumerate(top_career["roadmap"][:3], start=1):
                st.markdown(f"- **Phase {idx}:** {html.escape(step)}")
    else:
        st.info("Complete the 15-question assessment to generate your personalized career matches and roadmap.")


def show_activity(user: dict) -> None:
    st.markdown("## Activity Log")
    if user["role"] == "admin":
        st.caption("Showing all platform-wide user activity.")
        logs = db.get_all_activity()
    else:
        st.caption("Showing your recent account and assessment activity.")
        logs = db.get_user_activity(user["id"])

    if not logs:
        st.info("No activity recorded yet.")
        return

    st.dataframe(logs, use_container_width=True, hide_index=True)


def show_admin_panel(user: dict) -> None:
    if user["role"] != "admin":
        st.error("Access denied: Admin privileges required.")
        return

    st.markdown("## Admin Console — Whole Platform Activity")
    st.caption("Monitor all registered users, academic profiles, career matches, and live activity logs.")

    users_data = db.get_all_users_with_stats()
    all_logs = db.get_all_activity()

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Total Users", len(users_data))
    m2.metric("Admins", sum(1 for u in users_data if u["role"] == "admin"))
    m3.metric("Total Assessments", sum(u["total_assessments"] for u in users_data))
    m4.metric("Logged Events", len(all_logs))

    tab_logs, tab_users, tab_inspect = st.tabs(["All Activity Logs", "Users & Top Matches", "Inspect User Report"])

    with tab_logs:
        filter_action = st.selectbox(
            "Filter by action",
            ["ALL"] + sorted({row["action"] for row in all_logs}),
        )
        filtered = all_logs if filter_action == "ALL" else [r for r in all_logs if r["action"] == filter_action]
        st.dataframe(filtered, use_container_width=True, hide_index=True)

    with tab_users:
        st.dataframe(users_data, use_container_width=True, hide_index=True)

    with tab_inspect:
        if not users_data:
            st.info("No users found.")
            return
        options = {f"{u['name']} ({u['email']}) [ID: {u['id']}]": u["id"] for u in users_data}
        selected_label = st.selectbox("Select a user", list(options.keys()))
        selected_uid = options[selected_label]
        prof = db.get_profile(selected_uid)
        rep = db.latest_report(selected_uid)

        st.markdown("**Academic Profile**")
        st.json(prof or {"status": "Profile not completed"})

        st.markdown("**Latest Career Report**")
        if rep:
            for c in rep["careers"]:
                with st.container(border=True):
                    st.markdown(f"**{c['title']}** — Fit: `{c['fit_score']}%` | Salary: `{c['salary_range']}` | Demand: `{c['market_demand']}`")
                    st.write(c["summary"])
                    st.caption("Skill gaps: " + ", ".join(c["skill_gaps"]))
        else:
            st.info("This user has not completed an assessment yet.")


def show_skill_lab(user: dict) -> None:
    st.markdown("## Skill Lab")
    report = db.latest_report(user["id"])
    if not report or not report.get("careers"):
        st.info("Take the assessment first so we can build a skill checklist from your career matches.")
        st.button("Go to Assessment", type="primary", on_click=_go, args=("Assessment",))
        return

    role_titles = [c["title"] for c in report["careers"]]
    chosen_title = st.selectbox("Select target role", role_titles)
    career = next(c for c in report["careers"] if c["title"] == chosen_title)

    gaps = list(dict.fromkeys(career.get("skill_gaps", [])))
    if not gaps:
        st.success("No skill gaps listed for this role!")
        return

    st.caption("Check off skills as you learn them to track your readiness.")
    completed = sum(1 for skill in gaps if st.checkbox(f"Learned: {skill}", key=f"lab_{chosen_title}_{skill}"))
    pct = completed / len(gaps)
    st.progress(pct, text=f"{completed} of {len(gaps)} gap skills covered ({round(pct * 100)}%)")

    st.markdown("### Recommended Courses")
    for course in career.get("courses", []):
        st.markdown(f"- {html.escape(course)}")


def show_mentors(user: dict) -> None:
    st.markdown("## Mentors & Guidance")
    report = db.latest_report(user["id"])
    top_role = report["careers"][0]["title"] if report and report.get("careers") else "Software / AI Engineer"
    st.caption(f"Tailored guidance and mock prep prompts for **{top_role}**.")

    mentors = [
        {"name": "Ananya Verma", "role": "Senior AI & ML Engineer", "focus": "System Design, ML Projects, Internships", "slot": "Sat 5:00 PM IST"},
        {"name": "Rohan Kulkarni", "role": "Full-Stack & Backend Lead", "focus": "APIs, Databases, Git Workflows, Coding Rounds", "slot": "Sun 11:00 AM IST"},
        {"name": "Meera Nair", "role": "Career & Placement Coach", "focus": "Resume Reviews, Behavioral Interviews, Roadmaps", "slot": "Wed 7:00 PM IST"},
    ]
    for m in mentors:
        with st.container(border=True):
            st.markdown(f"### {m['name']} — *{m['role']}*")
            st.write(f"**Focus areas:** {m['focus']}")
            st.caption(f"Next office hours: {m['slot']}")
            if st.button("Request Guidance Session", key=f"mentor_{m['name']}"):
                db.log_activity(user["id"], user["email"], "MENTOR_REQUEST", f"Requested session with {m['name']}")
                st.success(f"Session request logged for {m['name']}!")


def show_settings(user: dict) -> None:
    st.markdown("## Settings")
    profile = db.get_profile(user["id"]) or {}

    with st.form("profile_settings"):
        st.subheader("Academic Profile")
        a, b = st.columns(2)
        stream = a.text_input("Stream", value=profile.get("stream") or "Engineering")
        spec = b.text_input("Specialization", value=profile.get("specialization") or "")
        year = a.text_input("Current year", value=profile.get("year") or "3rd")
        cgpa = b.number_input("CGPA (out of 10)", 0.0, 10.0, float(profile.get("cgpa") or 7.5), 0.1)
        tenth = a.number_input("10th marks (%)", 0.0, 100.0, float(profile.get("tenth") or 75.0), 0.5)
        twelfth = b.number_input("12th marks (%)", 0.0, 100.0, float(profile.get("twelfth") or 75.0), 0.5)
        if st.form_submit_button("Update Academic Profile", type="primary"):
            db.save_profile(user["id"], stream, spec.strip(), year, tenth, twelfth, cgpa)
            st.success("Academic profile updated.")

    with st.form("account_settings"):
        st.subheader("Account Credentials")
        new_name = st.text_input("Display Name", value=user["name"])
        new_pw = st.text_input("New Password (leave blank to keep current)", type="password")
        if st.form_submit_button("Save Account Changes"):
            if new_pw and len(new_pw) < 6:
                st.error("New password must be at least 6 characters.")
            else:
                db.update_user_account(user["id"], new_name, new_pw or None)
                st.session_state["user"]["name"] = new_name.strip()
                st.success("Account updated.")
                st.rerun()