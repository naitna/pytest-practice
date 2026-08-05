import json
import requests

with open("test_cases.json", "r", encoding="utf-8") as f:
    cases = json.load(f)

url = "https://jsonplaceholder.typicode.com/posts"

def test_all():
    for case in cases:
        r = requests.post(url, json=case["data"], timeout=5)
        assert r.status_code == 201
        for key, expected in case["check"].items():
            assert r.json()[key] == expected
