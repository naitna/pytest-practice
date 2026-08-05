import requests

url = "https://jsonplaceholder.typicode.com/posts"

# 三个测试数据，分开写，不套字典
actions = ["sign_in", "claim", "logout"]
pass_count = 0
fail_count = 0

for a in actions:
    r = requests.post(url, json={"action": a})
    result = r.json()

    if result["action"] == a:
        print(f"{a} 通过")
        pass_count += 1
    else:
        print(f"{a} 失败")
        fail_count += 1
print(f"通过：{pass_count}，失败：{fail_count}")