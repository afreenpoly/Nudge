from datetime import UTC, datetime
from zoneinfo import ZoneInfo

from sqlalchemy.exc import OperationalError

from backend.app.api import today
from backend.app.models import db


def test_unavailable(client, monkeypatch):
    def fail(*args, **kwargs):
        raise OperationalError("internal query", {}, Exception())

    monkeypatch.setattr(db.session, "execute", fail)
    response = client.get("/healthz")
    assert response.status_code == 503 and "internal" not in response.text


def test_local_midnight(app, monkeypatch):
    from importlib import import_module

    class Clock(datetime):
        @classmethod
        def now(cls, tz):
            return datetime(2026, 12, 18, 18, 30, tzinfo=UTC).astimezone(tz)

    monkeypatch.setattr(import_module("backend.app.api"), "datetime", Clock)
    with app.app_context():
        assert today().day == 19
        app.config["APP_TIMEZONE"] = ZoneInfo("UTC").key
        assert today().day == 18


def test_skip_and_closed_task(client):
    path = "/api/applications"
    a = client.post(
        path, json={"company": "Example", "role": "Engineer", "status": "Offer"}
    ).json
    t = client.get(path + "/" + str(a["id"])).json["followups"][0]
    url = f"/api/followups/{t['id']}/"
    assert client.post(url + "snooze", json={"days": 0}).status_code == 400
    assert client.post(url + "skip", json={}).json["status"] == "skipped"
    assert client.post(url + "done", json={}).status_code == 409


def test_hosted(monkeypatch):
    import pytest

    from backend.app import create_app

    monkeypatch.setenv("RENDER", "true")
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
    with pytest.raises(RuntimeError):
        create_app()
