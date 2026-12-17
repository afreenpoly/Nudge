import pytest

path = "/api/applications"
record = {"company": "Fern Example", "role": "Developer"}


def test_lifecycle(client, app):
    assert app.test_client().get(path).status_code == 401
    r = client.post(path, json=record)
    assert r.status_code == 201
    url = f"{path}/{r.json['id']}"
    for _ in range(2):
        assert client.post(url + "/move", json={"status": "Applied"}).json[
            "applied_date"
        ]
    assert len(client.get(url).json["events"]) == 2
    assert (
        client.patch(url, json={"notes": "Check later"}).json["notes"] == "Check later"
    )
    assert len(client.get(path).json) == 1
    assert client.delete(url, json={}).status_code == 200
    assert client.get(url).status_code == 404


@pytest.mark.parametrize(
    "bad",
    [
        {"company": " "},
        {"job_url": "javascript:x"},
        {"status": "Lost"},
        {"workspace_id": 1},
        {"match_score": 101},
        {"source": "bad"},
    ],
)
def test_validation(client, bad):
    r = client.post(path, json=record | bad)
    assert r.status_code == 400 and "message" in r.json["error"]
    assert client.get(path).json == []


def test_health(client):
    assert client.get("/healthz").json == {"status": "ok"}


def test_stats_and_settings(client):
    prefs = client.get("/api/settings").json
    prefs["days"]["nudge"] = 2
    assert client.put("/api/settings", json=prefs).json == prefs
    a = client.post(path, json=record | {"status": "Applied"}).json
    url = f"{path}/{a['id']}"
    assert client.get("/api/today").json["upcoming"][0]["kind"] == "nudge"
    for status in ("Interview", "Offer"):
        client.post(url + "/move", json={"status": status})
    stats = client.get("/api/stats").json
    assert stats["replies"] == stats["sent"] == 1
    assert stats["sources"][0]["rate"] == 100
    client.post("/api/demo", json={})
    assert client.get("/api/settings").json["days"]["nudge"] == 7
