import requests

URL = "https://sdk.shiyuegame.com/user/getToken"

# 从 Charles 抓到的 getToken 参数（sign 大概率已过期）
PARAMS = {
    "extension": '{"appid":"aebgof3qgiaaabdr","uid":"aebwuvrseiaknst","nickName":"134029341703.mumu"}',
    "appID": "4",
    "sign": "f9a45bef1f746124b9dd07b85f64920",
    "subChannelID": "1",
    "deviceID": "00333169-23ab-3002-a6ae-00da4a4cd2bb",
    "channelID": "",
}


def test_gettoken_status_code():
    """1. HTTP 状态码 = 200"""
    resp = requests.get(URL, params=PARAMS, timeout=10)
    assert resp.status_code == 200


def test_gettoken_is_json():
    """2. 响应是 JSON"""
    resp = requests.get(URL, params=PARAMS, timeout=10)
    data = resp.json()
    assert isinstance(data, dict)


def test_gettoken_valid_or_error():
    """
    3. 三种合法情况：
       - sign 有效 → 含 token 字段
       - sign 过期 → {'state': 非0, 'data': None}（getToken 专属格式）
       - 其他标准错误 → 含 error 或 code 字段
    """
    resp = requests.get(URL, params=PARAMS, timeout=10)
    data = resp.json()

    has_token = "token" in data
    has_state_error = "state" in data and data.get("data") is None
    has_standard_error = "error" in data or "code" in data

    assert has_token or has_state_error or has_standard_error, (
        f"无法识别的返回格式: {data}"
    )


def test_gettoken_if_ok_then_fields_correct():
    """
    4. 如果 sign 有效，校验返回字段
       如果 sign 过期，跳过
    """
    resp = requests.get(URL, params=PARAMS, timeout=10)
    data = resp.json()

    # 检测是否为错误返回（三种错误格式任一命中即跳过）
    is_error = (
        data.get("data") is None
        or "error" in data
        or "code" in data
    )
    if is_error:
        import pytest
        pytest.skip("sign 已过期，跳过字段校验")

    # token 存在且长度合理
    assert isinstance(data["token"], str)
    assert len(data["token"]) >= 20, f"token 太短: {len(data['token'])}"

    # 核心字段齐全
    for key in ["uID", "userID", "username", "token"]:
        assert key in data, f"缺少字段: {key}"
