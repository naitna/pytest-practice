# pytest 过渡练习（第 3 题 → 第 4 题中间补 3 道）
#
# 每道题只学一个新概念，不会一下子砸好几个给你。

import pytest
import requests


# ============================================================
# 过渡题 A：单个接口带参数（params）
# 难度：★★☆☆☆
# ============================================================
#
# 新概念：requests.get(..., params={}) 拼查询参数
#
# 背景：jsonplaceholder 的 /posts?userId=1 是查用户 1 的帖子
#
# 要求：写 test_user1_has_posts
#       - GET /posts?userId=1
#       - 断言返回的列表长度 > 0
def test_user1_has_posts():
    r = requests.get('https://jsonplaceholder.typicode.com/posts', params={'userId': 1})
    assert len(r.json()) > 0

# ============================================================
# 过渡题 B：try/except 兜底（先跑通最简单形态）
# 难度：★★★☆☆
# ============================================================
#
# 新概念：try/except 兜底，防止断网把 pytest 搞炸
#
# 背景：随便调一个公开接口，如果网络炸了就 skip
#
# 要求：写 test_fetch_users_safe
#       - GET /users
#       - 断言列表长度 > 0
#       - 用 try/except 把整段包起来，except 里 pytest.skip
#
# 提示：except 后面写 requests.RequestException
def test_fetch_users_safe():
    try:
        r = requests.get('https://jsonplaceholder.typicode.com/users')
        assert len(r.json()) > 0
    except requests.RequestException:
        pytest.skip('网络炸了')

# ============================================================
# 过渡题 C：两个独立接口各自 assert
# 难度：★★★☆☆
# ============================================================
#
# 新概念：一个测试函数里调两次不同接口，各自断言
#
# 要求：写 test_users_and_posts_exist
#       - GET /users   → 断言长度 > 0
#       - GET /posts   → 断言长度 > 0
#       - 两个接口之间没有依赖，只是放在同一个函数里
def test_users_and_posts_exist():
    r1 = requests.get('https://jsonplaceholder.typicode.com/users')
    assert len(r1.json()) > 0

    r2 = requests.get('https://jsonplaceholder.typicode.com/posts')
    assert len(r2.json()) > 0