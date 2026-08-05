import requests

def login_and_check(reward_type):
    url = "https://jsonplaceholder.typicode.com/posts"
    s = requests.Session()
    login_result = s.post(url, json={"action":"login"})
    reward_result = s.post(url, json={"action":reward_type})
    if reward_result.status_code == 201 and login_result.status_code == 201:
        print(f"领取{reward_type}成功")
    return

login_and_check("daily")
login_and_check("weekly")
login_and_check("monthly")