from datetime import date, timedelta

import tracker


def test_weak_topics_and_plan(tmp_path, monkeypatch):
    monkeypatch.setenv("STUDY_DB", str(tmp_path / "t.db"))
    tracker.save_score("OS", 1, 3)
    tracker.save_score("DBMS", 3, 3)
    assert tracker.get_weak_topics() == [{"topic": "os", "percent": 33}]
    plan = tracker.plan_revision((date.today() + timedelta(2)).isoformat())
    assert [p["topic"] for p in plan] == ["os", "os"]
