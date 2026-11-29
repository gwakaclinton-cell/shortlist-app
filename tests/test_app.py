from app import app


def test_api_accredited_with_case():
    client = app.test_client()
    response = client.post("/api/decide", json={"accredited": True, "case": True, "fourgl": False})
    assert response.status_code == 200
    assert response.get_json()["result"] == "Interview on 20th June"


def test_api_rejected():
    client = app.test_client()
    response = client.post("/api/decide", json={"accredited": False, "case": False, "fourgl": False})
    assert response.get_json()["result"] == "Rejected"


def test_home_page_loads():
    client = app.test_client()
    assert client.get("/").status_code == 200


def test_api_missing_field():
    client = app.test_client()
    response = client.post("/api/decide", json={"accredited": True})
    assert response.status_code == 400
    assert "Missing field" in response.get_json()["error"]


def test_api_wrong_type():
    client = app.test_client()
    response = client.post("/api/decide", json={"accredited": "yes", "case": True, "fourgl": False})
    assert response.status_code == 400


def test_api_no_json():
    client = app.test_client()
    response = client.post("/api/decide", data="not json")
    assert response.status_code == 400