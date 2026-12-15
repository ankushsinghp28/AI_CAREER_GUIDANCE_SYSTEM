import os
import time

from google import genai
from google.genai import types
from google.genai.errors import APIError
from pydantic import BaseModel

PRIMARY_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
FALLBACK_MODELS = [
    m.strip()
    for m in os.getenv("GEMINI_FALLBACK_MODELS", "gemini-2.5-flash").split(",")
    if m.strip()
]


class Career(BaseModel):
    title: str
    fit_score: int
    summary: str
    salary_range: str
    market_demand: str
    matched_skills: list[str]
    skill_gaps: list[str]
    roadmap: list[str]
    courses: list[str]


class Report(BaseModel):
    skills_detected: list[str]
    careers: list[Career]


def _is_retryable(exc: Exception) -> bool:
    msg = str(exc)
    if "404" in msg or "NOT_FOUND" in msg:
        return False
    if isinstance(exc, APIError) and getattr(exc, "code", None) in (429, 500, 502, 503, 504):
        return True
    return any(code in msg for code in ("503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "500", "INTERNAL"))


def analyze(api_key: str, profile: dict, qa: list[tuple[str, str]]) -> Report:
    transcript = "\n".join(f"Q: {q}\nA: {a}" for q, a in qa)
    prompt = f"""You are an expert career counsellor for students in India.
Using the academic profile and interview below, recommend the 3 best-fit tech careers.

Rules:
- fit_score is 0-100 and realistic; the three scores should differ.
- summary: 2-3 sentences explaining why this career fits this person.
- salary_range: typical fresher salary in India, e.g. "6-10 LPA".
- market_demand: one of High, Medium, Low.
- matched_skills: skills the person already has. skill_gaps: skills still missing.
- roadmap: exactly 5 short phases, in order.
- courses: 3-4 well-known course or platform names, no links.
- skills_detected: every relevant skill mentioned across the interview.

Academic profile: {profile}

Interview:
{transcript}
"""
    client = genai.Client(api_key=api_key)
    models_to_try = list(dict.fromkeys([PRIMARY_MODEL] + FALLBACK_MODELS))
    last_exc: Exception | None = None

    for model_name in models_to_try:
        for attempt in range(3):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=Report,
                    ),
                )
                return Report.model_validate_json(response.text)
            except Exception as exc:
                last_exc = exc
                if _is_retryable(exc) and attempt < 2:
                    time.sleep(1.5 * (2 ** attempt))  # 1.5s, then 3s
                    continue
                break  # move to next fallback model if available

    raise last_exc if last_exc else RuntimeError("Gemini analysis failed.")