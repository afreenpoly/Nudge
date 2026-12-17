"""Local-only Playwright target. Never loads user records or provider keys."""
from backend.app import create_app, db

app = create_app({"SQLALCHEMY_DATABASE_URI":"sqlite://","SESSION_COOKIE_SECURE":False,
                  "LLM_API_KEY":None,"APP_PASSWORD":None,"CRON_TOKEN":None})
with app.app_context():
    db.create_all()
result=app.test_cli_runner().invoke(args=["seed"])
if result.exit_code:
    raise result.exception
app.run(host="127.0.0.1",port=5128,threaded=False,use_reloader=False)
