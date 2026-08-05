import requests

url = "https://jsonplaceholder.typicode.com/posts"
data = {"name": "亚索"}
r = requests.post(url, json=data)
print(r.status_code)
if r.status_code == 201:
    print("成功")
else:
    print("失败")
result = r.json()
print(result["id"])