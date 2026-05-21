import requests

BASE_URL = "http://127.0.0.1:4010"


def test_get_users():
    response = requests.get(f"{BASE_URL}/users")

    assert response.status_code == 200

    body = response.json()

    assert body["users"][0]["name"] == "John"
    