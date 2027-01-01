from pytest_bdd import scenarios, given, when, then

from pages.Register import RegisterPage
from pages.auth import AuthPage
from pages.SelectEvent import eventPage
from pages.OrderDetails import Order_details

register_page = RegisterPage()
auth_page = AuthPage()
Event_page = eventPage()
Order_details_page = Order_details()

scenarios('Features/Event_booking.feature')

@given('the user is on the Registration page and the user has to fill the username and password and click on Create account button')
def user_on_registration_page(page, email,password):
    register_page.navigate()
    register_page.Register_user(email, password)
    
@when('the user reaches the login page and user has to fill the username and password and click on login button')
def user_on_login_page(page, email,password):
    auth_page.Login_user(email, password)
    
@when('the user has to select the event from the event page and click on Book now button')
def user_select_event(page):
    Event_page.select_event()
    
@when('the user reaches the booking page user has to fill all required fields and click confrim booking button')
def user_on_booking_page(page):
    Event_page.select_tickets()
    
@then('user should reach the Booking conformation page and user should see a confirmation message indicating that the booking was successful')
def user_sees_booking_confirmation(page,name,email,phone):
    Event_page.Booking_confirmation(name, email, phone)
    
@then('the user reaches the Order details page and user should click on the cancel booking button')
def user_on_order_details_page(page):
    Order_details_page.Order_details()
    
@then('the user should logout from the application and user should be redirected to the login page')
def user_logout(page):
    auth_page.Logout_User()
    