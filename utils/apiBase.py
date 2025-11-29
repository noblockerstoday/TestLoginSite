# API requests are contained within this utils file
from playwright.sync_api import Playwright

class APIUtils:

    # Get token during login workflow
    def userLogin(self, playwright : Playwright, user_credentials):
        user_email = user_credentials['userEmail']
        user_password = user_credentials['userPassword']

        api_request_context = playwright.request.new_context(base_url="https://practicetestautomation.com/practice-test-login/")
        response = api_request_context.post("/practice-test-login/",
                                 data={"userEmail": user_email, "userPassword": user_password})
        assert response.ok
        responseBody = response.json()
        return responseBody ["token"]
