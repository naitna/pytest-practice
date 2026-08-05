import requests

url = "https://this-website-does-not-exist-12345.com"

try:
    r = requests.get(url)
    print(r.status_code)
except requests.exceptions.ConnectionError:
    print("连接失败")
