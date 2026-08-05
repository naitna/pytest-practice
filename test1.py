def test_add():
    assert 1 + 1 == 2

def test_sub():
    assert 5 - 3 == 2

def test_fail():
    assert 2 * 3 == 7      # 故意写错，看 FAILED 长什么样
