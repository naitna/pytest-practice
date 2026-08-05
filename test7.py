import requests

url = "https://jsonplaceholder.typicode.com/posts"
data = ["login","sign","draw","fight","logout"]
success_count = 0
fail_count = 0
for i in data:
    r = requests.post(url, json={"name": i})
    if r.status_code == 201:
        print("success")
        success_count += 1
    else:
        print("fail")
        fail_count += 1

print("success_count:", success_count, "fail_count:", fail_count)
    