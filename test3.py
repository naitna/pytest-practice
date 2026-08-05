import requests

url = "https://jsonplaceholder.typicode.com/posts"
s = requests.Session()

try:
    #登录
    r = s.post(url,json={"player_id":1,"action":"sign_in"})
    print(r.status_code,r.json()["action"])
    #签到
    r = s.post(url,json={"player_id":1,"action":"check_in"})
    print(r.status_code,r.json()["action"])
    #领体力
    r = s.post(url,json={"player_id":1,"action":"get_energy"})
    print(r.status_code,r.json()["action"])
    #领金币
    r = s.post(url,json={"player_id":1,"action":"get_gold"})
    print(r.status_code,r.json()["action"])
except Exception as e:
    print("error",e)
