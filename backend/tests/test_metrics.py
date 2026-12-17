import secrets


def test_metrics(client, app, capsys):
    marker = secrets.token_hex()
    app.config["CRON_TOKEN"] = marker
    app.config["LLM_API_KEY"] = None
    endpoint = "/api/internal/daily-digest"
    assert client.post(endpoint).status_code == 403
    response = client.post(endpoint, headers={"X-Cron-Token": marker})
    assert response.json == {"due": 0, "sent": False}
    assert response.headers["X-Request-ID"]
    client.post("/api/jd/analyze", json={"text": "synthetic unique content"})
    metrics = client.get("/api/metrics").json
    assert metrics["fallback_rate"] == 1
    assert metrics["recent_runs"][0]["ok"]
    output = capsys.readouterr().out
    assert marker not in output and "synthetic unique content" not in output
    client.post("/api/demo", json={})
    assert client.get("/api/metrics").status_code == 403
