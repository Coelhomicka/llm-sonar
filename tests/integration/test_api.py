def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_integrated_flow(client, challenge_payload):
    challenge = client.post("/challenges", json=challenge_payload).json()
    submission = client.post(
        f"/challenges/{challenge['id']}/submissions",
        json={
            "model_name": "template-baseline",
            "model_version": "0.1.0",
            "generator_type": "template_baseline",
            "generated_code": "def add(a: int, b: int) -> int:\n    return a + b\n",
            "metadata": {"temperature": 0},
        },
    ).json()
    evaluation = client.post(f"/submissions/{submission['id']}/evaluate").json()
    ranking = client.get(f"/challenges/{challenge['id']}/ranking").json()
    dataset = client.get(f"/challenges/{challenge['id']}/dataset").json()
    export = client.post(
        "/datasets/export", json={"challenge_id": challenge["id"], "format": "jsonl"}
    ).json()
    exports = client.get("/datasets/exports").json()
    assert submission["metadata"] == {"temperature": 0}
    assert submission["generator_type"] == "template_baseline"
    assert evaluation["tests_passed"] == 1
    assert "performance_score" in evaluation
    assert ranking["ranking"][0]["model_name"] == "template-baseline"
    assert dataset["items"][0]["final_score"] == evaluation["final_score"]
    assert export["records_count"] == 1
    assert exports


def test_duplicate_slug_returns_conflict(client, challenge_payload):
    assert client.post("/challenges", json=challenge_payload).status_code == 201
    response = client.post("/challenges", json=challenge_payload)
    assert response.status_code == 409


def test_missing_challenge_children_return_404(client):
    assert client.get("/challenges/missing/submissions").status_code == 404
    assert client.get("/challenges/missing/ranking").status_code == 404
    assert client.get("/challenges/missing/dataset").status_code == 404
    assert client.post("/datasets/export", json={"challenge_id": "missing"}).status_code == 404
