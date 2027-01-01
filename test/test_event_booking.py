import uuid
from playwright.sync_api import Page, expect

from pages.Register import RegisterPage
from pages.auth import AuthPage
from pages.SelectEvent import eventPage
from pages.OrderDetails import Order_details

def test_eventValidation(page: Page):

    # Test data
    email = f"demo_{uuid.uuid4().hex[:8]}@example.com"
    password = "Demo@123"
    name = "Demo User"
    phone = "1234567890"

    
    register_page = RegisterPage(page)
    Auth_page = AuthPage(page)
    Event_page = eventPage(page)
    Order_details_page = Order_details(page)
   
    # STEP 1: Registration
    register_page.navigate()
    register_page.Register_user(email, password)
    

    

    # STEP 2: Login
    Auth_page.Login_user(email, password)

    # STEP 3: Select Event
    Event_page.select_event()
    # STEP 4: Select 5 Tickets
    
    Event_page.select_tickets()
    # STEP 5: Enter Customer Details
    Event_page.Booking_confirmation(name, email, phone)
    # STEP 6: Confirm Booking
    

    # STEP 7: Open My Bookings
    Order_details_page.Order_details()

    # STEP 10: Logout
    Auth_page.Logout_User()

    
    
       
    