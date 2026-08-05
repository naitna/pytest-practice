import requests

url = "https://jsonplaceholder.typicode.com/posts"

def test_sign_in():
    r = requests.post(url, json={"action": "sign_in"},timeout=5)
    assert r.status_code == 201
    assert r.json()["action"] == "sign_in"

def test_claim():
    r = requests.post(url, json={"action": "claim"},timeout=5)
    assert r.status_code == 201
    assert r.json()["action"] == "claim"

def test_logout():
    r = requests.post(url, json={"action": "logout"},timeout=5)
    assert r.status_code == 201
    assert r.json()["action"] == "logout"
