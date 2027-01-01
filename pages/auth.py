
from playwright.sync_api import Page, expect


class AuthPage:

    def __init__(self, page: Page):
        self.page = page

    def Login_user(self, email, password):

        # Check whether registration already logged in the user
        logout_button = self.page.get_by_role(
            "button", name="Logout"
        )

        if logout_button.is_visible():
            print("User is already logged in.")
            return

        # Otherwise perform login
        self.page.get_by_role(
            "link", name="Sign in"
        ).click()

        self.page.locator("#email").fill(email)
        self.page.locator("#password").fill(password)

        self.page.locator("#login-btn").click()

        expect(logout_button).to_be_visible(timeout=15000)

    def Logout_User(self):

        self.page.get_by_role(
            "button", name="Logout"
        ).click()

        expect(
            self.page.locator("h1").filter(
                has_text="Sign in to EventHub"
            )
        ).to_be_visible()
