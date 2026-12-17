import os
import secrets
from pathlib import Path

from flask import Flask, abort, send_from_directory
from flask_migrate import Migrate
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.exceptions import HTTPException

from . import jd as jd_routes  # noqa: F401
from .api import api
from .auth import seed_demo
from .models import Workspace, db
from .monitor import instrument

ROOT = Path(__file__).resolve().parents[2]


def create_app(config=None):
    app = Flask(__name__, static_folder=None)
    url = os.getenv("DATABASE_URL") or "sqlite:///nudge.db"
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            url = "postgresql+psycopg://" + url[len(prefix) :]
    app.config.update(
        SQLALCHEMY_DATABASE_URI=url,
        SQLALCHEMY_ENGINE_OPTIONS={"pool_pre_ping": True},
        APP_TIMEZONE=os.getenv("APP_TIMEZONE") or "Asia/Kolkata",
        MAX_CONTENT_LENGTH=200000,
    )
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY") or secrets.token_hex(32)
    app.config.update(
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE") == "1",
    )
    for key in ("APP_PASSWORD", "CRON_TOKEN", "LLM_API_KEY", "LLM_PROVIDER"):
        app.config[key] = os.getenv(key)
    app.config.update(config or {})
    if (
        os.getenv("RENDER") == "true"
        and not app.testing
        and (
            not url.startswith("postgresql+psycopg://")
            or not all(
                os.getenv(k) for k in ("SECRET_KEY", "APP_PASSWORD", "CRON_TOKEN")
            )
            or not app.config["SESSION_COOKIE_SECURE"]
        )
    ):
        raise RuntimeError("Hosted environment is incomplete")
    db.init_app(app)

    @app.after_request
    def protect(response):
        response.headers.update(
            {
                "X-Content-Type-Options": "nosniff",
                "X-Frame-Options": "DENY",
                "Referrer-Policy": "no-referrer",
                "Content-Security-Policy": "default-src 'self'; style-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'",
            }
        )
        response.headers["Cache-Control"] = "no-store"
        return response

    Migrate(app, db, directory=str(ROOT / "backend/migrations"))
    instrument(app)
    app.register_blueprint(api)

    @app.errorhandler(ValidationError)
    def invalid(exc):
        return {
            "error": {"code": "validation", "message": "Check the submitted fields."}
        }, 400

    @app.errorhandler(HTTPException)
    def http(exc):
        return {"error": {"code": str(exc.code), "message": exc.name}}, exc.code

    @app.errorhandler(SQLAlchemyError)
    def storage(exc):
        db.session.rollback()
        return {"error": {"code": "storage", "message": "Storage unavailable."}}, 503

    @app.cli.command("seed")
    def seed():
        for name in ["private", "demo"]:
            if not db.session.scalar(db.select(Workspace).filter_by(name=name)):
                ws = Workspace(name=name)
                db.session.add(ws)
                db.session.flush()
                if name == "demo":
                    seed_demo(ws)
        db.session.commit()

    @app.get("/healthz")
    def health():
        db.session.execute(db.text("SELECT 1"))
        return {"status": "ok"}

    @app.get("/")
    @app.get("/<path:path>")
    def ui(path=""):
        if path.startswith("api/"):
            abort(404)
        return send_from_directory(
            ROOT / "frontend/dist", path if path.startswith("assets/") else "index.html"
        )

    return app
