from app import app


def test_index():
    response = app.test_client().get("/")
	hola
    assert response.status_code == 200
    assert response.json == {
        "message": "DevSecOps demo aplikazioa"
    }
