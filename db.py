"""SQLite database and authentication helpers."""
import hashlib
import hmac
import json
import os
import sqlite3
from datetime import datetime

DB_PATH = "careerai.db"
ADMIN_EMAIL = os.getenv("ADMIN_EMAIL", "").strip().lower()
ADMIN_CODE = os.getenv("ADMIN_SIGNUP_CODE", "ADMIN123")


def conn() -> sqlite3.Connection:
    c = sqlite3.connect(DB_PATH, check_same_thread=False)
    c.row_factory = sqlite3.Row
    return c


def init_db() -> None:
    with conn() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'student', created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS profiles (
            user_id INTEGER PRIMARY KEY, stream TEXT, specialization TEXT, year TEXT,
            tenth REAL, twelfth REAL, cgpa REAL);
        CREATE TABLE IF NOT EXISTS assessments (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER NOT NULL,
            answers_json TEXT NOT NULL, created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT, assessment_id INTEGER NOT NULL,
            rank INTEGER NOT NULL, career TEXT NOT NULL, fit REAL NOT NULL, details_json TEXT);
        CREATE TABLE IF NOT EXISTS activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER,
            actor_email TEXT NOT NULL, action TEXT NOT NULL, details TEXT NOT NULL,
            created_at TEXT NOT NULL);
        """)


def _hash(password: str, salt: bytes | None = None) -> str:
    salt = salt or os.urandom(16)
    return f"{salt.hex()}:{hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 120_000).hex()}"


def _verify(password: str, stored: str) -> bool:
    try:
        salt_hex, digest = stored.split(":", 1)
        return hmac.compare_digest(
            _hash(password, bytes.fromhex(salt_hex)).split(":", 1)[1], digest
        )
    except ValueError:
        return False


def log_activity(user_id: int | None, actor_email: str, action: str, details: str = "") -> None:
    with conn() as c:
        c.execute(
            "INSERT INTO activity_logs (user_id, actor_email, action, details, created_at) VALUES (?,?,?,?,?)",
            (user_id, actor_email, action, details, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        )


def register(
    name: str,
    email: str,
    password: str,
    account_type: str = "User",
    admin_code: str = "",
) -> tuple[bool, str]:
    name, email = name.strip(), email.strip().lower()
    if not name or "@" not in email or len(password) < 6:
        return False, "Enter your name, a valid email and a password of at least 6 characters."

    if account_type == "Admin":
        if ADMIN_CODE and admin_code.strip() != ADMIN_CODE:
            return False, "Invalid Admin Access Code."
        role = "admin"
    else:
        role = "admin" if ADMIN_EMAIL and email == ADMIN_EMAIL else "student"

    try:
        with conn() as c:
            cur = c.execute(
                "INSERT INTO users (name, email, password_hash, role, created_at) VALUES (?,?,?,?,?)",
                (name, email, _hash(password), role, datetime.now().strftime("%Y-%m-%d %H:%M")),
            )
            uid = cur.lastrowid
        log_activity(uid, email, "REGISTER", f"Created {role} account for {name}")
        return True, f"{account_type} account created. You can sign in now."
    except sqlite3.IntegrityError:
        return False, "An account with this email already exists."


def login(email: str, password: str) -> dict | None:
    with conn() as c:
        row = c.execute("SELECT * FROM users WHERE email = ?", (email.strip().lower(),)).fetchone()
    if row and _verify(password, row["password_hash"]):
        user = dict(row)
        log_activity(user["id"], user["email"], "LOGIN", f"Signed in as {user['role']}")
        return user
    return None


def update_user_account(user_id: int, name: str, password: str | None = None) -> None:
    with conn() as c:
        row = c.execute("SELECT email FROM users WHERE id = ?", (user_id,)).fetchone()
        email = row["email"] if row else f"user_id={user_id}"
        if password:
            c.execute(
                "UPDATE users SET name = ?, password_hash = ? WHERE id = ?",
                (name.strip(), _hash(password), user_id),
            )
        else:
            c.execute("UPDATE users SET name = ? WHERE id = ?", (name.strip(), user_id))
    log_activity(user_id, email, "SETTINGS_UPDATE", "Updated account settings")


def get_profile(user_id: int) -> dict | None:
    with conn() as c:
        row = c.execute("SELECT * FROM profiles WHERE user_id = ?", (user_id,)).fetchone()
    return dict(row) if row else None


def save_profile(user_id: int, stream, specialization, year, tenth, twelfth, cgpa) -> None:
    with conn() as c:
        c.execute(
            "INSERT OR REPLACE INTO profiles VALUES (?,?,?,?,?,?,?)",
            (user_id, stream, specialization, year, tenth, twelfth, cgpa),
        )
        row = c.execute("SELECT email FROM users WHERE id = ?", (user_id,)).fetchone()
        email = row["email"] if row else f"user_id={user_id}"
    log_activity(user_id, email, "PROFILE_SAVED", f"{stream} | {specialization} | Year {year} | CGPA {cgpa}")


def save_report(user_id: int, answers: list[str], report_json: str) -> None:
    """Store an assessment and its top careers."""
    data = json.loads(report_json)
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    with conn() as c:
        cur = c.execute(
            "INSERT INTO assessments (user_id, answers_json, created_at) VALUES (?,?,?)",
            (user_id, json.dumps({"answers": answers, "skills": data["skills_detected"]}), now),
        )
        for rank, career in enumerate(data["careers"], start=1):
            c.execute(
                "INSERT INTO results (assessment_id, rank, career, fit, details_json) VALUES (?,?,?,?,?)",
                (cur.lastrowid, rank, career["title"], career["fit_score"], json.dumps(career)),
            )
        row = c.execute("SELECT email FROM users WHERE id = ?", (user_id,)).fetchone()
        email = row["email"] if row else f"user_id={user_id}"
    top = data["careers"][0] if data.get("careers") else None
    detail = f"Top match: {top['title']} ({top['fit_score']}%)" if top else "Completed assessment"
    log_activity(user_id, email, "ASSESSMENT_COMPLETED", detail)


def latest_report(user_id: int) -> dict | None:
    with conn() as c:
        a = c.execute(
            "SELECT * FROM assessments WHERE user_id = ? ORDER BY id DESC LIMIT 1", (user_id,)
        ).fetchone()
        if not a:
            return None
        rows = c.execute(
            "SELECT details_json FROM results WHERE assessment_id = ? ORDER BY rank", (a["id"],)
        ).fetchall()
    return {
        "created_at": a["created_at"],
        "skills": json.loads(a["answers_json"])["skills"],
        "careers": [json.loads(r["details_json"]) for r in rows],
    }


def get_user_activity(user_id: int) -> list[dict]:
    with conn() as c:
        rows = c.execute(
            "SELECT * FROM activity_logs WHERE user_id = ? ORDER BY id DESC LIMIT 50", (user_id,)
        ).fetchall()
    return [dict(r) for r in rows]


def get_all_activity() -> list[dict]:
    with conn() as c:
        rows = c.execute("SELECT * FROM activity_logs ORDER BY id DESC LIMIT 200").fetchall()
    return [dict(r) for r in rows]


def get_all_users_with_stats() -> list[dict]:
    with conn() as c:
        rows = c.execute("""
            SELECT
                u.id, u.name, u.email, u.role, u.created_at,
                p.stream, p.specialization, p.year, p.cgpa,
                COUNT(DISTINCT a.id) AS total_assessments,
                (SELECT r.career FROM results r
                 JOIN assessments a2 ON r.assessment_id = a2.id
                 WHERE a2.user_id = u.id ORDER BY a2.id DESC, r.rank ASC LIMIT 1) AS top_career,
                (SELECT r.fit FROM results r
                 JOIN assessments a2 ON r.assessment_id = a2.id
                 WHERE a2.user_id = u.id ORDER BY a2.id DESC, r.rank ASC LIMIT 1) AS top_fit
            FROM users u
            LEFT JOIN profiles p ON u.id = p.user_id
            LEFT JOIN assessments a ON u.id = a.user_id
            GROUP BY u.id
            ORDER BY u.id DESC
        """).fetchall()
    return [dict(r) for r in rows]