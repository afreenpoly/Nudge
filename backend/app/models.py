from datetime import UTC, datetime

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
C = db.Column


def now():
    return datetime.now(UTC).replace(tzinfo=None)


class Workspace(db.Model):
    id = C(db.Integer, primary_key=True)
    name = C(db.String(16), unique=True, nullable=False)


class Application(db.Model):
    id = C(db.Integer, primary_key=True)
    workspace_id = C(db.ForeignKey("workspace.id"), nullable=False, index=True)
    company = C(db.String(150), nullable=False)
    role = C(db.String(150), nullable=False)
    job_url = C(db.Text)
    source = C(db.String(30), nullable=False)
    status = C(db.String(20), nullable=False)
    applied_date = C(db.Date)
    location = C(db.String(150))
    notes = C(db.Text)
    jd_text = C(db.Text)
    jd_type = C(db.String(16))
    match_score = C(db.Integer)
    match_reasons = C(db.JSON)
    created_at = C(db.DateTime, default=now, nullable=False)
    updated_at = C(db.DateTime, default=now, onupdate=now, nullable=False)
    events = db.relationship(
        "StageEvent", cascade="all, delete-orphan", order_by="StageEvent.id"
    )
    tasks = db.relationship("Followup", cascade="all, delete-orphan")


class StageEvent(db.Model):
    id = C(db.Integer, primary_key=True)
    application_id = C(db.ForeignKey("application.id"), nullable=False, index=True)
    from_status = C(db.String(20))
    to_status = C(db.String(20), nullable=False)
    at = C(db.DateTime, default=now, nullable=False)


class Followup(db.Model):
    __table_args__ = (db.UniqueConstraint("application_id", "source_rule", "kind"),)
    id = C(db.Integer, primary_key=True)
    application_id = C(db.ForeignKey("application.id"), nullable=False, index=True)
    due_date = C(db.Date, nullable=False)
    kind = C(db.String(30), nullable=False)
    message_draft = C(db.Text)
    status = C(db.String(16), default="pending", nullable=False)
    created_at = C(db.DateTime, default=now, nullable=False)
    source_rule = C(db.String(80), nullable=False)


class CronRun(db.Model):
    id = C(db.Integer, primary_key=True)
    started_at = C(db.DateTime, default=now)
    finished_at = C(db.DateTime)
    ok = C(db.Boolean)
    details = C(db.JSON)


class Setting(db.Model):
    key = C(db.String(80), primary_key=True)
    value = C(db.JSON, nullable=False)
