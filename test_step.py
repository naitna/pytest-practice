# ====== 第一步：没有 fixture，纯函数 ======

def test_no_fixture():
    """最原始的写法：测试函数里自己造数据"""
    name = "张三"
    assert name == "张三"


# ====== 第二步：把造数据的逻辑抽成 fixture（return 版）======

import pytest

@pytest.fixture
def name():
    """fixture 就是一个专门造数据的函数"""
    return "张三"

def test_with_fixture(name):
    """pytest 看到参数叫 name，自动找到上面的 fixture，把 '张三' 传进来"""
    assert name == "张三"


# ====== 第三步：return 改成 yield（行为一模一样）======

@pytest.fixture
def name2():
    print("   >>> yield 上面的代码：测试前执行")
    yield "李四"
    print("   >>> yield 下面的代码：测试后执行")

def test_with_yield(name2):
    assert name2 == "李四"

# 跑这题时加 -s 参数才能看到 print：
#   python -m pytest test_step.py::test_with_yield -s

"""
总结：
    return   →  给数据，结束
    yield    →  给数据，暂停；测试跑完再回来继续

区别只有一句：yield 下面还可以写清理代码。
"""