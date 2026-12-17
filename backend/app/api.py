from datetime import date, datetime
from typing import Literal
from zoneinfo import ZoneInfo

from flask import Blueprint, abort, current_app, request, session
from pydantic import BaseModel, ConfigDict, Field, HttpUrl, TypeAdapter, field_validator

from .models import Application, StageEvent, Workspace, db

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
