# pytest 练习题（由浅入深，共 5 题）
import pytest
import requests
"""
说明：
- 所有题目写在同一个 test_practice.py 里，按顺序做
- 用 python -m pytest test_practice.py -v 验证
- 答案不做限制，只要 pytest 跑出 PASSED 就行
"""

# ============================================================
# 第 1 题：基础 assert + 数据驱动
# 难度：★☆☆☆☆
# ============================================================
# 要求：写一个函数 test_addition，用 parametrize 传入 3 组 (a, b, expected)，
#       断言 a + b == expected
#
# 提示：
#   @pytest.mark.parametrize("a,b,expected", [...])
#   def test_addition(a, b, expected):
#       ...
@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (5, 3, 8),
    (0, 0, 0),
])
def test_addition(a, b, expected):
    assert a + b == expected
# ============================================================
# 第 2 题：条件跳过
# 难度：★★☆☆☆
# ============================================================
# 要求：写一个函数 test_divide，接收 (a, b, expected)
#       - b != 0 时：断言 a / b == expected
#       - b == 0 时：用 pytest.skip 跳过
#
# 测试数据：(6, 3, 2) / (5, 2, 2.5) / (1, 0, 0)
# 最终结果应为 2 passed + 1 skipped
@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2),
    (5, 2, 2.5),
    (1, 0, 0),
])
def test_divide(a,b,expected):
    if b != 0:
        assert a / b == expected
    else:
        pytest.skip("b is 0")

# ============================================================
# 第 3 题：请求封装 + 多分支断言
# 难度：★★★☆☆
# ============================================================
# 背景：以下 URL 是 jsonplaceholder 的公开接口
# URL = "https://jsonplaceholder.typicode.com/posts"
#
# 要求：
#   1. 写一个 fixture 叫 `api_response`，在里面发 GET 请求
#   2. 写 test_post_count：断言返回的列表长度 > 0
#   3. 写 test_first_post_has_keys：断言第一条数据包含 userId / id / title / body 四个字段
#
# 提示：
#   @pytest.fixture
#   def api_response():
#       resp = requests.get(URL)
#       return resp.json()
@pytest.fixture
def api_response():
    resp = requests.get("https://jsonplaceholder.typicode.com/posts")
    return resp.json()
def test_post_count(api_response):
    assert len(api_response) > 0
def test_first_post_has_keys(api_response):
    assert "userId" in api_response[0]
    assert "id" in api_response[0]
    assert "title" in api_response[0]
    assert "body" in api_response[0]
# ============================================================
# 第 4 题：多接口串联 + 异常处理
# 难度：★★★★☆
# ============================================================
#
# 拆解思路：
#   第①步：GET /users 拿到用户列表
#   第②步：取 users[0]["id"] 作为第一个用户的 ID
#   第③步：GET /posts?userId={id} 拿该用户的帖子
#   第④步：断言帖子列表长度 > 0
#
#   关键：整个过程包在 try/except 里，就算断网也不炸

def test_user_has_posts():
    try:
        # ① 拿用户列表
        users = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10).json()

        # ② 取第一个用户的 id
        first_user_id = users[0]["id"]

        # ③ 查这个用户的帖子
        posts = requests.get(
            "https://jsonplaceholder.typicode.com/posts",
            params={"userId": first_user_id},
            timeout=10,
        ).json()

        # ④ 断言至少有一篇
        assert len(posts) > 0, f"用户 {first_user_id} 没有帖子"

    except requests.RequestException:
        pytest.skip("网络异常，跳过")


# ============================================================
# 第 5 题：自己设计用例（综合）
# 难度：★★★★★
# ============================================================
#
# 拆解思路：
#   正常场景 → postId=1 有评论，验数量 > 0，验 email 含 @
#   边界场景 → postId=99999 不存在，验返回空列表 []
#   fixture → 抽一个发请求的前置，两个测试函数共用

URL = "https://jsonplaceholder.typicode.com/comments"

@pytest.fixture
def comments_for_post1():
    """前置：取帖子 1 的评论列表"""
    resp = requests.get(URL, params={"postId": 1}, timeout=10)
    return resp.json()


def test_comments_not_empty(comments_for_post1):
    """正常：帖子1有评论"""
    assert len(comments_for_post1) > 0, "帖子1应该至少有一条评论"


def test_comments_email_format(comments_for_post1):
    """正常：每条评论的email都包含@"""
    for comment in comments_for_post1:
        assert "@" in comment["email"], f"email格式异常: {comment['email']}"


def test_comments_invalid_postid():
    """边界：不存在的帖子ID返回空列表"""
    resp = requests.get(URL, params={"postId": 99999}, timeout=10)
    assert resp.json() == [], "不存在的postId应返回空列表"
