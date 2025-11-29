from playwright.sync_api import expect


class Homepage:

    def __init__(self, page):
        self.page = page


    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client")

    def verifyPage(self):
        expect(self.page).to_have_url("https://practicetestautomation.com/logged-in-successfully/")
        expect(self.page.get_by_text("Logged In Successfully")).to_be_visible()
        self.page.locator(".wp-block-button__link").click()
        expect(self.page).to_have_url("https://practicetestautomation.com/practice-test-login/")
