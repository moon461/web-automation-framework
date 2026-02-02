import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options


# scope="session" 表示整个测试过程中只启动一次浏览器
# 如果你想每个文件启动一次，可以用 scope="module"
@pytest.fixture(scope="session")
def driver():
    # 1. 环境清理
    os.environ.pop('HTTP_PROXY', None)
    os.environ.pop('HTTPS_PROXY', None)

    # 2. 浏览器配置
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)

    # 3. 启动浏览器
    service = Service(ChromeDriverManager().install())
    _driver = webdriver.Chrome(service=service, options=chrome_options)
    _driver.maximize_window()

    yield _driver  # yield 之前是初始化，yield 之后是清理

    # _driver.quit() # 测试全部结束后关闭