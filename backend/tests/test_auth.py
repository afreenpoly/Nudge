import secrets


def test_isolated(app, client):
    marker = secrets.token_hex()
    app.config.update({"APP_PASSWORD": marker, "CRON_TOKEN": marker})
    path = "/api/applications"
    owner = client.post(
        path, json={"company": "Synthetic", "role": "Engineer", "status": "Applied"}
    ).json
    url = f"{path}/{owner['id']}"
    demo = app.test_client()
    assert demo.post("/api/demo", json={}).json["workspace"] == "demo"
    assert demo.get(url).status_code == 404
    assert demo.patch(url, json={"company": "X"}).status_code == 404
    assert demo.delete(url, json={}).status_code == 404
    task = client.get(url).json["followups"][0]
    assert demo.post(f"/api/followups/{task['id']}/skip", json={}).status_code == 404
    assert demo.post("/api/internal/demo-reset").status_code == 403
    assert (
        demo.post(
            "/api/internal/demo-reset", headers={"X-Cron-Token": marker}
        ).status_code
        == 200
    )
    assert len(demo.get(path).json) == 7
    assert client.get(url).status_code == 200
    assert (
        demo.post("/api/login", json={"password": marker}).json["workspace"]
        == "private"
    )
    assert demo.post("/api/logout", json={}).json["workspace"] is None
    assert demo.get(path).status_code == 401


def test_login_limits(client):
    assert (
        client.post(
            "/api/login", json={}, headers={"Origin": "https://example.invalid"}
        ).status_code
        == 403
    )
    for _ in range(5):
        assert client.post("/api/login", json={}).status_code == 401
    assert client.post("/api/login", json={}).status_code == 429


def test_cap(client):
    client.post("/api/demo", json={})
    for i in range(44):
        assert client.post(
            "/api/applications", json={"company": "Example", "role": str(i)}
        ).status_code == (201 if i < 43 else 409)
