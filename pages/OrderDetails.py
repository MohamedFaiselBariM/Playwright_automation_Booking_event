class Order_details:
    def __init__(self, page):
        self.page = page
        
    def Order_details(self):
        self.page.get_by_role("button", name="View My Bookings").click()
        self.page.get_by_role("button", name="View Details").first.click()
        self.page.get_by_test_id("cancel-booking-btn").first.click()