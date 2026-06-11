import json
import os

import pytest
from playwright.sync_api import Playwright
from project1.playwright1.pageObjects.login import LoginPage
from project1.playwright1.utils.apiBase import APIUtils

# Get the directory of the current test file
current_dir = os.path.dirname(os.path.abspath(__file__))
credentials_path = os.path.join(current_dir, '../data/credentials.json')

with open(credentials_path) as f:
    testData = json.load(f)
    print(testData)
    user_credentials_list = testData['user_credentials_json']

@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_web_api(playwright:Playwright, browserInstance, user_credentials):
    userEmail = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]
    # browser = playwright.chromium.launch(headless = False)
    # context = browser.new_context()
    # page = context.new_page()

    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(userEmail, userPassword)

    orderHistoryPage = dashboardPage.clickOrdersLink()
    orderDetailsPage = orderHistoryPage.selectOrder(orderId)
    orderDetailsPage.verifyOrderMessage()
    # context.close()
    # browser.close()

