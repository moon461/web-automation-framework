import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from common.yaml_util import read_yaml


class Testruoyi:

    # 加上 01，确保最先跑
    def test_01_login(self, driver):
        print(f"DEBUG: driver type is {type(driver)}")
        driver.get("http://localhost:80")
        wait = WebDriverWait(driver, 10)
        driver.find_element(By.XPATH, "//input[@placeholder='账号']").send_keys("")
        driver.find_element(By.XPATH, "//input[@placeholder='密码']").send_keys("")
        driver.find_element(By.XPATH, "//span[text()='登 录']").click()
        wait.until(EC.presence_of_element_located((By.XPATH, "//span[text()='系统管理']")))

    # 加上 02，确保登录后跳转
    def test_02_go_to_user_manage(self, driver):
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='系统管理']"))).click()
        wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='用户管理']"))).click()

    # 加上 03，这里会根据 user_data 循环 3 次
    @pytest.mark.parametrize("case", read_yaml("data/add_user.yaml"))
    def test_03_add_user(self, driver,case):
        wait = WebDriverWait(driver, 10)

        # 1. 每一轮都要重新找“新增”按钮
        add_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[text()='新增']")))
        add_btn.click()

        # 2. 等待弹窗出现
        wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='添加用户']")))

        # 3. 填写数据 (使用你的精准定位)
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[@role='dialog']//input[@placeholder='请输入用户昵称']"))).send_keys(case["nickname"])
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[@role='dialog']//input[@placeholder='请输入用户名称']"))).send_keys(case["username"])
        wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//div[@role='dialog']//input[@placeholder='请输入手机号码']"))).send_keys(case["phone"])
        # 别忘了密码，否则提交不了
        driver.find_element(By.XPATH, "//div[@role='dialog']//input[@placeholder='请输入用户密码']").send_keys(case["password"])

        # 4. 点击确定
        submit_xpath = "//div[@role='dialog'][@aria-label='添加用户']//button[contains(., '确')]"
        submit_btn = wait.until(EC.presence_of_element_located((By.XPATH, submit_xpath)))
        driver.execute_script("arguments[0].click();", submit_btn)

        # 5. 【非常重要】等待弹窗消失
        # 如果不等待弹窗消失就进入下一轮，下一轮的“新增”按钮可能点不到
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//div[@role='dialog'][@aria-label='添加用户']")))

        # 6. 【可选】多等一下若依的“操作成功”提示消失，确保页面干净
        # time.sleep(1) # 调试时可以加上，稳定后再删
        print(f">>> 添加成功，准备下一条...")