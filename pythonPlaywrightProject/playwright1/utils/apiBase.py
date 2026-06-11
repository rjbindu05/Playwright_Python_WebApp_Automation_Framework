from playwright.sync_api import Playwright

orderspayload = {"orders": [{"country": "India","productOrderedId": "6960eac0c941646b7a8b3e68"}]}


class APIUtils:

    def getToken(self, playwright:Playwright, user_credentials2):
        user_Email = user_credentials2["userEmail"]
        userPassword = user_credentials2["userPassword"]
        api_login_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_login_request_context.post("api/ecom/auth/login",
                                       data = {"userEmail": user_Email, "userPassword": userPassword})
        assert response.ok
        print(response.json())
        responseBody = response.json()
        return responseBody["token"]


    def createOrder(self, playwright:Playwright, user_credentials2):
        token = self.getToken(playwright, user_credentials2)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        response = api_request_context.post("/api/ecom/order/create-order",
                                 data = orderspayload,
                                 headers = {"Authorization":token,
                                            "Content-type":"application/json"})
        print(response.json())
        responseBody = response.json()
        orderId = responseBody["orders"][0]
        return orderId