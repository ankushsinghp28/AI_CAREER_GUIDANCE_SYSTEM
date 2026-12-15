"""Editable user profile: details, links, completion bar and stats."""
import sqlite3

import streamlit as st

DB_PATH = "career_guide.db"
FIELDS = {
    "college": "College",
    "degree": "Degree",
    "grad_year": "Graduation year",
    "city": "City",
    "phone": "Phone",
    "github": "GitHub link",
    "linkedin": "LinkedIn link",
    "dream_role": "Dream role",
    "bio": "Short bio",
}


def _connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    columns = ", ".join(f"{f} TEXT DEFAULT ''" for f in FIELDS)
    conn.execute(f"CREATE TABLE IF NOT EXISTS user_details (user_id INTEGER PRIMARY KEY, {columns})")
    return conn


def profile_section(user_id: int) -> dict:
    """Draw the profile area and return the saved details."""
    conn = _connect()
    row = conn.execute("SELECT * FROM user_details WHERE user_id = ?", (user_id,)).fetchone()
    data = {f: (row[f] if row else "") for f in FIELDS}
    reports, best = conn.execute(
        "SELECT COUNT(*), COALESCE(MAX(top_match), 0) FROM analyses WHERE user_id = ?", (user_id,)
    ).fetchone()

    filled = sum(bool(v) for v in data.values())
    st.progress(filled / len(FIELDS), text=f"Profile {round(100 * filled / len(FIELDS))}% complete")
    left, right = st.columns(2)
    left.metric("Reports", reports)
    right.metric("Best match", f"{best}%")

    for field, label in (("github", "GitHub"), ("linkedin", "LinkedIn")):
        if data[field].startswith("https://"):
            st.link_button(label, data[field], use_container_width=True)

    with st.expander("✏️ Edit profile"):
        with st.form("profile_form"):
            new = {}
            for field, label in FIELDS.items():
                widget = st.text_area if field == "bio" else st.text_input
                new[field] = widget(label, value=data[field], key=f"pf_{user_id}_{field}").strip()
            if st.form_submit_button("Save profile", type="primary"):
                marks = ", ".join("?" * (len(FIELDS) + 1))
                with conn:
                    conn.execute(
                        f"INSERT OR REPLACE INTO user_details (user_id, {', '.join(FIELDS)}) VALUES ({marks})",
                        (user_id, *new.values()),
                    )
                conn.close()
                st.rerun()
    conn.close()
    return data
