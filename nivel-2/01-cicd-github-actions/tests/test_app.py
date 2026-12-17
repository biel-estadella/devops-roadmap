import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../app")))

from app import app  # noqa: E402


def test_index():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["estado"] == "ok"


def test_suma():
    client = app.test_client()
    response = client.get("/suma/2/3")
    assert response.status_code == 200
    assert response.get_json()["resultado"] == 6
