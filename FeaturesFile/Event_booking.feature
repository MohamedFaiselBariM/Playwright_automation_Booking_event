Feature: Event Booking
    As a user
    I want to be able to book events
    So that I can Participate in them

    Scenario: User books an event and Cancelled successfully
        Given the user is on the Registration page and the user has to fill the username and password and click on Create account button
        When the user reaches the login page and user has to fill the username and password and click on login button
        And the user has to select the event from the event page and click on Book now button
        And the user reaches the booking page user has to fill all required fields and click confrim booking button
        Then user should reach the Booking conformation page and user should see a confirmation message indicating that the booking was successful
        And the user reaches the Order details page and user should click on the cancel booking button.
        And the user should logout from the application and user should be redirected to the login page
        