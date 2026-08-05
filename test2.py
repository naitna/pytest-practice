import requests

url = "https://jsonplaceholder.typicode.com/posts"
data = {"player_id": 1, "nickname": "亚索", "level": 45,"job": "战士"}

try:
    r = requests.post(url, json=data)
    if r.status_code in (200,201):
        print(r.status_code)
    else:
        print("error")
    if r.json()["player_id"] == 1:
        print("play_id通过")
    else:
        print("error")
    if r.json()["nickname"] == "亚索":
        print("nickname通过")
    else:
        print("error")
    if r.json()["level"] == 45:
        print("level通过")
    else:
        print("error")
    if r.json()["job"] == "战士":
        print("job通过")
    else:
        print("error")
    
except Exception as e:
    print("error",e)