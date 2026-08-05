import requests
import json

def test_player_json():
    with open("player.json","r",encoding="utf-8") as f:
        player = json.load(f)

    assert player["player_id"] == 10086
def test_post_sig():
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {"action":"sign_in"}
    r = requests.post(url,json=data)
    assert r.status_code == 201
def test_post_claim():
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {"action":"claim_daily"}
    r = requests.post(url,json=data)
    assert r.status_code == 201