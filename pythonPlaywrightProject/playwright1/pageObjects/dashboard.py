from project1.playwright1.pageObjects.orderHistory import OrderHistoryPage


class DashboardPage:
    def __init__(self, page):
        self.page = page

    def clickOrdersLink(self):
        self.page.get_by_role("button", name="ORDERS").click()
        orderHistoryPage = OrderHistoryPage(self.page)
        return orderHistoryPage

