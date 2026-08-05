import requests

def test_status():
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=5)
    assert r.status_code == 200

def test_get_post():
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=5)
    assert r.status_code == 200
    assert r.json()["id"] == 1