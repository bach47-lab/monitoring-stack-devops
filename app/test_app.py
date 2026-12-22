from app import app


def test_home_returns_running():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.get_json()["status"] == "running"


def test_metrics_exposes_request_counter():
    client = app.test_client()
    client.get("/")
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"app_requests_total" in response.data
