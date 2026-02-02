import requests

class RequestUtil:
    def __init__(self, session):
        self.session = session

    def send_request(self, method, url, **kwargs):
        # 统一处理请求，这里可以加入 Allure 日志或 Python Logging
        method = str(method).lower()
        res = getattr(self.session, method)(url, **kwargs)
        print(f"\n接口路径: {url} | 状态码: {res.status_code} | 响应: {res.text}")
        return res
