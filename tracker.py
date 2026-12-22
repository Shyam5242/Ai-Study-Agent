"""Quiz scores and revision planning, stored in SQLite."""
import os
import sqlite3
from contextlib import closing
from datetime import date, timedelta


def _db():
    con = sqlite3.connect(os.getenv("STUDY_DB", "progress.db"))
    con.execute("CREATE TABLE IF NOT EXISTS scores (topic TEXT, correct INT, total INT, day TEXT)")
    return con


def save_score(topic: str, correct: int, total: int) -> str:
    """Save a quiz result for a topic."""
    if total <= 0 or not 0 <= correct <= total:
        return "Invalid score: need 0 <= correct <= total and total > 0."
    with closing(_db()) as con, con:
        con.execute("INSERT INTO scores VALUES (?, ?, ?, ?)",
                    (topic.strip().lower(), correct, total, date.today().isoformat()))
    return f"Saved {correct}/{total} for {topic}."


def get_weak_topics(threshold: int = 70) -> list[dict]:
    """List topics scoring below the threshold percentage, weakest first."""
    with closing(_db()) as con:
        rows = con.execute(
            "SELECT topic, 100 * SUM(correct) / SUM(total) AS pct FROM scores "
            "GROUP BY topic HAVING pct < ? ORDER BY pct", (threshold,)).fetchall()
    return [{"topic": t, "percent": p} for t, p in rows]


def plan_revision(exam_date: str) -> list[dict] | str:
    """Plan one weak topic per day until the exam. exam_date is YYYY-MM-DD."""
    try:
        days = (date.fromisoformat(exam_date) - date.today()).days
    except ValueError:
        return "Use the date format YYYY-MM-DD."
    weak = get_weak_topics()
    if days <= 0 or not weak:
        return "Nothing to plan: the exam date must be in the future and you need a weak topic."
    return [{"date": (date.today() + timedelta(d)).isoformat(), "topic": weak[d % len(weak)]["topic"]}
            for d in range(min(days, 30))]
