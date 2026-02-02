import time

import pytest
import os

if __name__ == '__main__':
    # 运行测试并生成 allure 报告数据
    pytest.main()
    time.sleep(3)
    # 如果安装了 allure，可以生成预览报告
    os.system("allure generate ./temps -o ./reports --clean")