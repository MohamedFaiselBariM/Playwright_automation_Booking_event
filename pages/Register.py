
from playwright.sync_api import Page, expect


class RegisterPage:

    def __init__(self, page: Page):
        self.page = page

        self.register_email = page.locator("#register-email")
        self.register_password = page.locator("#register-password")
        self.confirm_password = page.get_by_placeholder(
            "Repeat your password"
        )
        self.create_account = page.get_by_role(
            "button", name="Create Account"
        )

    def navigate(self):
        self.page.goto(
            "https://eventhub.rahulshettyacademy.com/login"
        )

        self.page.get_by_role(
            "link", name="Register"
        ).click()

        expect(self.register_email).to_be_visible()

    def Register_user(self, email, password):

        self.register_email.fill(email)
        self.register_password.fill(password)
        self.confirm_password.fill(password)

        expect(self.create_account).to_be_enabled()

        self.create_account.click()

        # Wait for registration navigation or completion.
        # We will verify the actual success condition once
        # the application's response is known.
        self.page.wait_for_load_state("domcontentloaded")
