from datetime import UTC, date, datetime, timedelta
from typing import Literal
from zoneinfo import ZoneInfo

from flask import Blueprint, abort, current_app, request, session
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, TypeAdapter, field_validator

from .models import Application, Followup, Setting, StageEvent, Workspace, db
from .rules import DEFAULTS, bucket, draft, schedule

api = Blueprint("api", __name__, url_prefix="/api")
Status = Literal[
    "Saved", "Applied", "Screening", "Interview", "Offer", "Rejected", "Ghosted"
]
Source = Literal["referral", "linkedin", "naukri", "company_site", "other"]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Move(Input):
    status: Status
    applied_date: date | None = None
    interview_date: date | None = None


class Record(Input):
    company: str = Field(min_length=1, max_length=150)
    role: str = Field(min_length=1, max_length=150)
    job_url: str = Field(default="", max_length=2000)
    location: str = Field(default="", max_length=150)
    notes: str = Field(default="", max_length=6000)
    source: Source = "other"
    jd_text: str = Field(default="", max_length=12000)
    jd_type: Literal["java", "ai", "devops", "other"] | None = None
    match_score: int | None = Field(None, ge=0, le=100, strict=True)
    match_reasons: list[str] = Field(default_factory=list, max_length=100)

    @field_validator("job_url")
    @classmethod
    def url(cls, v):
        if v:
            parsed = TypeAdapter(HttpUrl).validate_python(v)
            if parsed.username or parsed.password:
                raise ValueError("credentials")
            return str(parsed)
        return v


class Create(Record, Move):
    status: Status = "Saved"


def today():
    return datetime.now(ZoneInfo(current_app.config["APP_TIMEZONE"])).date()


def data():
    body = request.get_json()
    if not isinstance(body, dict):
        abort(400)
    return body


def workspace(lock=False):
    name = session.get("workspace")
    if name not in ("demo", "private"):
        abort(401)
    query = db.select(Workspace).filter_by(name=name)
    return db.session.scalar(query.with_for_update() if lock else query) or abort(401)


def scoped():
    return db.select(Application).filter_by(workspace_id=workspace().id)


def get_app(id):
    return db.session.scalar(scoped().filter_by(id=id).with_for_update()) or abort(404)


def dump(obj):
    def value(v):
        if isinstance(v, datetime):
            return v.isoformat() + "Z"
        return v.isoformat() if isinstance(v, date) else v

    return {
        c.name: value(getattr(obj, c.name))
        for c in obj.__table__.columns
        if c.name != "workspace_id"
    }


def move_to(app, change):
    if app.status == change.status:
        return
    if change.applied_date and change.applied_date > today():
        abort(400)
    if change.applied_date or change.status == "Applied":
        app.applied_date = change.applied_date or today()
    event = StageEvent(from_status=app.status, to_status=change.status)
    app.status = change.status
    app.events.append(event)
    db.session.flush()
    for task in app.tasks:
        if task.status in ("pending", "snoozed"):
            task.status = "skipped"
    anchor = (
        app.applied_date
        if app.status == "Applied"
        else (
            change.interview_date if app.status in ("Interview", "Screening") else None
        )
        or today()
    )
    for kind, due in schedule(
        app.status, anchor, settings_for(app.workspace_id)["days"]
    ):
        app.tasks.append(
            Followup(
                kind=kind,
                due_date=due,
                source_rule=f"{event.id}:{kind}",
                message_draft=draft(app, kind),
            )
        )


def create_record(ws, body):
    app = Application(
        workspace_id=ws.id, **body.model_dump(exclude=set(Move.model_fields))
    )
    db.session.add(app)
    move_to(app, body)
    return app


@api.route("/applications", methods=["GET", "POST"])
def applications():
    if request.method == "GET":
        return [
            dump(a)
            for a in db.session.scalars(scoped().order_by(Application.id.desc()))
        ]
    ws = workspace(True)
    if (
        ws.name == "demo"
        and db.session.scalar(
            db.select(db.func.count(Application.id)).filter_by(workspace_id=ws.id)
        )
        >= 50
    ):
        abort(409)
    app = create_record(ws, Create.model_validate(data()))
    db.session.commit()
    return dump(app), 201


@api.route("/applications/<int:id>", methods=["GET", "PATCH", "DELETE"])
def detail(id):
    app = get_app(id)
    if request.method == "DELETE":
        db.session.delete(app)
        db.session.commit()
        return {}, 200
    if request.method == "PATCH":
        old = {k: getattr(app, k) for k in Record.model_fields}
        fields = Record.model_validate(old | data())
        for k, v in fields.model_dump().items():
            setattr(app, k, v)
        db.session.commit()
    return dump(app) | {
        "events": [dump(e) for e in app.events],
        "followups": [dump(t) for t in app.tasks],
    }


@api.post("/applications/<int:id>/move")
def move(id):
    app = get_app(id)
    move_to(app, Move.model_validate(data()))
    db.session.commit()
    return dump(app)


def settings_for(wid):
    saved = db.session.get(Setting, f"prefs:{wid}")
    return (
        saved.value
        if saved
        else {
            "days": DEFAULTS,
            "skills": [
                "Java",
                "Python",
                "React",
                "Flask",
                "SQL",
                "MongoDB",
                "TailwindCSS",
                "C",
                "C++",
                "AI",
                "DevOps",
            ],
        }
    )


@api.get("/today")
def daily():
    clock = today()
    ws = workspace()
    days = settings_for(ws.id)["days"]
    zone = ZoneInfo(current_app.config["APP_TIMEZONE"])
    result = {
        "today": [],
        "upcoming": [],
        "overdue": [],
        "stale": [],
        "date": clock.isoformat(),
    }
    for app in db.session.scalars(scoped().options(db.selectinload(Application.tasks))):
        info = {
            "application_id": app.id,
            "role": app.role,
            "company": app.company,
            "stage": app.status,
        }
        last = app.updated_at.replace(tzinfo=UTC).astimezone(zone).date()
        if (
            app.status not in ("Rejected", "Ghosted")
            and (clock - last).days >= days["stale"]
        ):
            result["stale"].append(info)
        for t in app.tasks:
            group = bucket(t.due_date, clock)
            if group and t.status in ("pending", "snoozed"):
                result[group].append(dump(t) | info)
    for key in ("today", "upcoming", "overdue"):
        result[key].sort(key=lambda item: item["due_date"])
    return result


@api.post("/followups/<int:id>/<action>")
def act(id, action):
    task = db.session.scalar(
        db.select(Followup)
        .join(Application)
        .where(Followup.id == id, Application.workspace_id == workspace().id)
        .with_for_update()
    ) or abort(404)
    if task.status not in ("pending", "snoozed"):
        abort(409)
    if action == "snooze":
        days = data().get("days", 1)
        if type(days) is not int or not 1 <= days <= 365:
            abort(400)
        task.due_date = max(today(), task.due_date) + timedelta(days=days)
        task.status = "snoozed"
    elif action in ("done", "skip"):
        task.status = {"done": "done", "skip": "skipped"}[action]
    else:
        abort(404)
    db.session.commit()
    return dump(task)


class Preferences(Input):
    days: dict[str, int]
    skills: list[str] = Field(max_length=60)


@api.route("/settings", methods=["GET", "PUT"])
def settings():
    wid = workspace().id
    if request.method == "PUT":
        prefs = Preferences.model_validate(data())
        if (
            set(prefs.days) != set(DEFAULTS)
            or any(not 1 <= v <= 365 for v in prefs.days.values())
            or any(not s or len(s) > 60 for s in prefs.skills)
        ):
            abort(400)
        db.session.merge(Setting(key=f"prefs:{wid}", value=prefs.model_dump()))
        db.session.commit()
    return settings_for(wid)


@api.get("/stats")
def stats():
    end = today()
    start = end - timedelta(days=6)
    zone = ZoneInfo(current_app.config["APP_TIMEZONE"])
    groups = {}
    replies = 0
    for app in db.session.scalars(
        scoped().options(db.selectinload(Application.events))
    ):
        responses = [
            e.at.replace(tzinfo=UTC).astimezone(zone).date()
            for e in app.events
            if e.to_status in ("Screening", "Interview", "Offer", "Rejected")
        ]
        if responses and start <= min(responses) <= end:
            replies += 1
        if app.applied_date and start <= app.applied_date <= end:
            row = groups.setdefault(
                app.source, {"source": app.source, "sent": 0, "answered": 0}
            )
            row["sent"] += 1
            row["answered"] += bool(responses)
            row["rate"] = round(100 * row["answered"] / row["sent"])
    return {
        "start": start.isoformat(),
        "end": end.isoformat(),
        "sent": sum(row["sent"] for row in groups.values()),
        "replies": replies,
        "sources": list(groups.values()),
    }
