
from playwright.sync_api import Page, expect


class eventPage:

    def __init__(self, page: Page):
        self.page = page

        # Event locator
        self.event_link = self.page.get_by_role(
            "link",
            name="Hollywood Monsoon Night — Los Angeles"
        )

        # Ticket increase button
        self.increase_button = self.page.get_by_role(
            "button",
            name="+"
        )

        # Customer details locators
        self.customer_name = self.page.locator("#customerName")
        self.customer_email = self.page.locator("#customer-email")
        self.customer_phone = self.page.locator("#phone")

    # STEP 1: Select Event
    def select_event(self):
        expect(self.event_link).to_be_visible()
        self.event_link.click()

    # STEP 2: Select Tickets
    def select_tickets(self):
        expect(self.increase_button).to_be_visible()

        for _ in range(5):
            self.increase_button.click()

    # STEP 3: Enter Customer Details
    def Booking_confirmation(self, name, email, phone):
        self.customer_name.fill(name)
        self.customer_email.fill(email)
        self.customer_phone.fill(phone)
        self.page.get_by_role("button", name="Confirm Booking").click()
        
        booking_confirmation = self.page.locator("h3").filter(
                has_text="Booking Confirmed!"
            )
        
       # expect(self.booking_confirmation).to_be_visible()
