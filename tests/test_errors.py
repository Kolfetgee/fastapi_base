from fastapi.testclient import TestClient

from src.main import app


def test_error_response_hides_exception_details():
    with TestClient(app, raise_server_exceptions=False) as client:
        response = client.get("/crash")
        assert response.status_code == 500
        assert response.json() == {"detail": "Internal server error"}
        assert client.get("/").status_code == 200
