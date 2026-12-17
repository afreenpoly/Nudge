import json
from functools import wraps
from secrets import token_hex
from time import monotonic

from flask import abort, g, request, session

from .api import api, dump, today, workspace
from .models import Application, CronRun, Followup, Setting, Workspace, db, now


def instrument(app):
    @app.before_request
    def start():
        g.rid = token_hex(12)
        g.start = monotonic()

    @app.after_request
    def record(response):
        response.headers["X-Request-ID"] = g.rid
        print(
            json.dumps(
                {
                    "request_id": g.rid,
                    "method": request.method,
                    "endpoint": request.endpoint,
                    "status": response.status_code,
                    "ms": round(1000 * (monotonic() - g.start)),
                }
            ),
            flush=True,
        )
        return response


def mark_analysis(wid, path):
    key = f"analysis:{wid}:{path}"
    row = db.session.get(Setting, key, with_for_update=True)
    if row:
        row.value += 1
    else:
        db.session.add(Setting(key=key, value=1))
    db.session.commit()


def job(name):
    def decorator(fn):
        @wraps(fn)
        def wrapped():
            from .auth import cron_auth

            cron_auth()
            run = CronRun(started_at=now(), details={"job": name})
            db.session.add(run)
            db.session.commit()
            try:
                result = fn()
                run.ok = True
                run.details = {"job": name, **result}
                return result
            except Exception:
                db.session.rollback()
                run.ok = False
                raise
            finally:
                run.finished_at = now()
                db.session.commit()

        return wrapped

    return decorator


@api.post("/internal/daily-digest")
@job("daily-digest")
def digest():
    count = db.session.scalar(
        db.select(db.func.count(Followup.id))
        .join(Application)
        .join(Workspace)
        .where(
            Workspace.name == "private",
            Followup.status.in_(["pending", "snoozed"]),
            Followup.due_date <= today(),
        )
    )
    return {"due": count, "sent": False}


@api.get("/metrics")
def metrics():
    if session.get("workspace") != "private":
        abort(403)
    wid = workspace().id
    totals = {}
    for mode in ("llm", "fallback"):
        row = db.session.get(Setting, f"analysis:{wid}:{mode}")
        totals[mode] = row.value if row else 0
    total = sum(totals.values())
    runs = db.session.scalars(db.select(CronRun).order_by(CronRun.id.desc()).limit(20))
    return {
        "applications": db.session.scalar(
            db.select(db.func.count(Application.id)).filter_by(workspace_id=wid)
        ),
        "analysis": totals,
        "fallback_rate": totals["fallback"] / total if total else None,
        "recent_runs": [dump(r) for r in runs],
    }
