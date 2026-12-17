import hmac
import os
import time
from collections import defaultdict, deque
from datetime import timedelta
from threading import Lock

from flask import abort, current_app, request, session

from .api import Create, api, create_record, data, today
from .models import Application, Setting, Workspace, db
from .monitor import job

lock = Lock()


def throttle(operation, limit, period=60):
    ip = request.remote_addr
    if os.getenv("RENDER") == "true" and request.access_route:
        ip = request.access_route[-1]
    with lock:
        buckets = current_app.extensions.setdefault("limits", defaultdict(deque))
        now = time.monotonic()
        if len(buckets) > 10000:
            for key in list(buckets):
                if not buckets[key] or buckets[key][-1] < now - 3600:
                    del buckets[key]
        queue = buckets[(operation, ip)]
        while queue and queue[0] <= now - period:
            queue.popleft()
        if len(queue) >= limit:
            abort(429)
        queue.append(now)


def matches(name, value):
    expected = current_app.config.get(name)
    return bool(
        expected
        and isinstance(value, str)
        and hmac.compare_digest(expected.encode(), value.encode())
    )


def cron_auth():
    if not matches("CRON_TOKEN", request.headers.get("X-Cron-Token")):
        abort(403)


@api.before_request
def origin():
    if request.method not in ("GET", "HEAD", "OPTIONS") and not request.path.startswith(
        "/api/internal/"
    ):
        if not request.is_json or request.headers.get("Sec-Fetch-Site") == "cross-site":
            abort(403)
        if request.origin and request.origin not in (
            "http://" + request.host,
            "https://" + request.host,
        ):
            abort(403)


@api.get("/session")
def identity():
    return {"workspace": session.get("workspace")}


@api.post("/login")
def login():
    throttle("login", 5)
    if not matches("APP_PASSWORD", data().get("password")):
        abort(401)
    session.clear()
    session["workspace"] = "private"
    return identity()


@api.post("/demo")
def demo():
    session.clear()
    session["workspace"] = "demo"
    return identity()


@api.post("/logout")
def logout():
    session.clear()
    return identity()


def seed_demo(ws):
    examples = [
        ("Kite & Fern", "Backend Engineer", "Applied", 9, "referral"),
        ("Amber Fjord", "Java Developer", "Applied", 7, "linkedin"),
        ("Sprout Atlas", "Platform Engineer", "Interview", 1, "company_site"),
        ("Moonlit Loom", "API Developer", "Applied", 4, "naukri"),
        ("Pebble Orbit", "Software Engineer", "Saved", 0, "other"),
        ("Lime Harbour", "Cloud Engineer", "Screening", 0, "referral"),
        ("Ochre Finch", "Data Engineer", "Rejected", 3, "linkedin"),
    ]
    for company, role, status, age, source in examples:
        anchor = today() - timedelta(days=age)
        create_record(
            ws,
            Create(
                company=company,
                role=role,
                status=status,
                source=source,
                applied_date=anchor if status != "Saved" else None,
                interview_date=anchor,
            ),
        )


@api.post("/internal/demo-reset")
@job("demo-reset")
def reset():
    ws = db.session.scalar(
        db.select(Workspace).filter_by(name="demo").with_for_update()
    )
    for app in db.session.scalars(
        db.select(Application).filter_by(workspace_id=ws.id)
    ).all():
        db.session.delete(app)
    prefs = db.session.get(Setting, f"prefs:{ws.id}")
    if prefs:
        db.session.delete(prefs)
    db.session.flush()
    seed_demo(ws)
    return {"reset": True}
