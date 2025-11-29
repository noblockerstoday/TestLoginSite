import json
import pytest
from playwright.sync_api import Playwright, expect
from pageObjects.login import LoginPage
from utils.apiBase import APIUtils

# create json file > store in utils > convert to Python object > access in test
# open credentials file containing test data
# load as json as python object
with open('data/valid_credentials.json') as f:
    test_data = json.load(f)
    user_credentials_list = test_data['user_credentials']


@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_valid_user_login(playwright : Playwright, browserInstance, user_credentials):
    userName = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]
    api_utils = APIUtils()

    # Login Page
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    homePage = loginPage.login(userName, userPassword)

    # Homepage
    homePage = homePage.verifyPage()

