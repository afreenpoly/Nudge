from datetime import date, timedelta

import pytest

from backend.app.rules import DEFAULTS, bucket, schedule

day = date(2026, 12, 18)


@pytest.mark.parametrize(
    "status,delta",
    [
        ("Applied", [7, 14, 21]),
        ("Interview", [1, 7]),
        ("Screening", [1, 7]),
        ("Offer", [2]),
        ("Saved", []),
        ("Ghosted", []),
        ("Rejected", []),
    ],
)
def test_offsets(status, delta):
    assert [(due - day).days for kind, due in schedule(status, day, DEFAULTS)] == delta


@pytest.mark.parametrize(
    "offset,key",
    [(-1, "overdue"), (0, "today"), (1, "upcoming"), (7, "upcoming"), (8, None)],
)
def test_buckets(offset, key):
    assert bucket(day + timedelta(days=offset), day) == key


def test_actions(client, monkeypatch):
    from importlib import import_module

    monkeypatch.setattr(import_module("backend.app.api"), "today", lambda: day)
    path = "/api/applications"
    a = client.post(
        path,
        json={
            "company": "Example",
            "role": "Tester",
            "status": "Applied",
            "applied_date": "2026-12-10",
        },
    ).json
    url = path + "/" + str(a["id"])
    client.post(url + "/move", json={"status": "Applied"})
    assert len(client.get(url).json["followups"]) == 3
    view = client.get("/api/today").json
    assert len(view["overdue"]) == 1
    for key, action in [("overdue", "snooze"), ("upcoming", "done")]:
        target = "/api/followups/" + str(view[key][0]["id"]) + "/" + action
        assert client.post(target, json={}).status_code == 200
    assert client.get("/api/today").json["upcoming"][0]["due_date"] == "2026-12-19"
    client.post(url + "/move", json={"status": "Rejected"})
    assert [t["status"] for t in client.get(url).json["followups"]] == [
        "skipped",
        "done",
        "skipped",
    ]
