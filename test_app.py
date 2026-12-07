from app import app, run_cost_audit

def test_audit_calculation():
    audit = run_cost_audit()
    assert audit["servers_to_stop"] == 3
    assert audit["daily_savings_sgd"] == 30

def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"