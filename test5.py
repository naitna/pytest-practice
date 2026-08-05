import requests

url = "https://jsonplaceholder.typicode.com/posts"
data = {"player_id": 1, "nickname": "亚索", "level": 45, "job": "战士"}

checks = [
    {"field": "player_id", "expected": 1},
    {"field": "nickname",   "expected": "亚索"},
    {"field": "level",      "expected": 45},
    {"field": "job",        "expected": "战士"},
    {"field": "hp",         "expected": 9999},
]

r = requests.post(url, json=data)
result = r.json()

i = 0
for check in checks:
    i = i + 1
    field = check["field"]
    expected = check["expected"]
    
    if field in result:                          # 先看这个字段存不存在
        actual = result[field]                   # 取实际值
        if actual != expected:                   # 跟期望值比
            print("第", i, "项失败")
    else:
        print("第", i, "项失败，字段不存在")
