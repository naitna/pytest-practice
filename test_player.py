player = {"name": "亚索", "level": 45, "job": "战士"}

def test_name():
    assert player["name"] == "亚索"

def test_level():
    assert player["level"] == 45

def test_job():
    assert player["job"] == "法师"    # 故意写错
