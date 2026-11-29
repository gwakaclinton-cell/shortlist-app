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