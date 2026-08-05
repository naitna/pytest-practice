import requests
import json

# 读本地玩家数据
with open("player.json", "r", encoding="utf-8") as f:
    player = json.load(f)

pid = player["player_id"]

url = "https://jsonplaceholder.typicode.com/posts"
headers = {"Authorization": "Bearer 1234567890"}

s = requests.Session()

try:
    # 签到
    r = s.post(url, json={"player_id": pid, "action": "sign_in"}, headers=headers)
    print(r.status_code, r.json()["action"])

    # 领每日奖励
    r = s.post(url, json={"player_id": pid, "action": "claim_daily"}, headers=headers)
    print(r.status_code, r.json()["action"])

except Exception as e:
    print("请求失败:", e)
