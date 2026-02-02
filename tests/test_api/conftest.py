import pytest
import requests


# 定义一个全局的 session 固件，级别为 session (整个测试过程中只登录一次)
@pytest.fixture(scope="session")
def admin_session():

    sess = requests.session()

    # 因为验证码已关，直接发送登录请求
    login_url = "http://localhost/dev-api/login"
    login_data = {
        "username": "admin",
        "password": "admin123"  # 默认密码
    }

    response = sess.post(login_url, json=login_data)
    token = response.json().get("token")

    # 将 Token 注入 header，后续所有请求自动带上
    sess.headers.update({"Authorization": f"Bearer {token}"})

    yield sess # yield 之前是前置登录，yield 之后可以写后置清理
    sess.close()


