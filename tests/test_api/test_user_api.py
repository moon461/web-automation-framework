import pytest
from common.yaml_util import read_yaml

# 基础路径
BASE_URL = "http://localhost:80"


@pytest.mark.parametrize("case", read_yaml("data/user_data.yaml"))
def test_ruoyi_api(admin_session,case):
    """
    admin_session: 自动调用 conftest.py 里的登录逻辑
    case: 自动读取 yaml 里的数据
    """
    print(f"\n测试用例开始，使用夹具: {admin_session}")
    print(f"Session headers: {admin_session.headers}")
    print("-----")
    url = BASE_URL + case['url']

    # 使用封装好的 send_request 发送请求
    res = admin_session.request(
        method=case['method'],
        url=url,
        params=case.get('params'),
        json=case.get('json')
    )
    if res.status_code != 200:
        print(f"警告！状态码是 {res.status_code}")
        print(f"服务器返回的内容是: {res.text}")
    # 断言
    assert res.status_code == case['expect']['code']
    assert res.json()['msg'] == "查询成功" or res.json()['code'] == 200