import requests


class BaseApi:
    def __init__(self):
        # 1. 定义接口的基础地址 (建议后续放入 config.yaml)
        self.base_url = "http://localhost:80"

    def send_request(self, method, url, **kwargs):
        """
        统一请求发送方法
        :param method: 请求方式 GET/POST/PUT/DELETE
        :param url: 接口路径 (不含 http://localhost:80)
        :param kwargs: 其他参数 (params, json, headers)
        :return: 响应对象
        """
        # 2. URL 拼接：把 http://localhost:80 和 /dev-api/login 拼起来
        full_url = self.base_url + url

        # 3. 打印日志 (实际项目中这里会调用 logger)
        print(f"\n======== 正在执行接口 ========")
        print(f"URL: {full_url}")
        print(f"Method: {method}")
        if "json" in kwargs:
            print(f"Data: {kwargs['json']}")

        # 4. 发送请求 (这里可以加 try-except 异常处理)
        try:
            res = requests.request(method, full_url, **kwargs)
            return res
        except Exception as e:
            print(f"请求发送失败: {e}")
            raise