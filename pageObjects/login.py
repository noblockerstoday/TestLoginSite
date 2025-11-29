from playwright.sync_api import expect
from .homepage import Homepage


class LoginPage:

    def __init__(self, page):
        self.page = page


    def navigate(self):
        self.page.goto("https://practicetestautomation.com/practice-test-login/")


    def login(self, userEmail, userPassword):
        self.page.locator("#username").fill(userEmail)
        self.page.locator("#password").fill(userPassword)
        self.page.get_by_role("button", name="Submit").click()
        expect(self.page).to_have_url("https://practicetestautomation.com/logged-in-successfully/")
        homePage = Homepage(self.page)
        return homePage

    def login_invalid_username(self, userEmail, userPassword):
        self.page.locator("#username").fill(userEmail)
        self.page.locator("#password").fill(userPassword)
        self.page.get_by_role("button", name="Submit").click()
        expect(self.page.locator("#error", has_text="Your username is invalid!")).to_be_visible()

    def login_invalid_user_password(self, userEmail, userPassword):
        self.page.locator("#username").fill(userEmail)
        self.page.locator("#password").fill(userPassword)
        self.page.get_by_role("button", name="Submit").click()
        expect(self.page.locator("#error", has_text="Your password is invalid!")).to_be_visible()



