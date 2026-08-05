# yield 最简练习：一个列表，加进去 → 测试 → 拿出来
import pytest

# fixture：测试前往列表里塞一个东西，测试后拿走
@pytest.fixture
def player():
    players = []                     # 空列表
    players.append("战士")           # ① 测试前：加人
    yield players                    # ② 暂停，把列表交给测试函数
    players.clear()                  # ③ 测试后：清空

def test_player_exists(player):
    assert "战士" in player
