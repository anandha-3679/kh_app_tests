# test_appointments.py
import pytest
from playwright.sync_api import sync_playwright

def test_appointment_booking_and_cancellation():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Bypassing login step using pause (or reuse session context if automated)
        page.goto("https://uat.kamineniportal.pages.dev/")
        print("\n[PAUSED] Please log in and navigate to the 'Book Appointment' screen, then Resume.")
        page.pause()

        # 1. Check if Consultation Cost/Price is displayed on screen
        # Looking for common price indicators like '₹', 'INR', or 'Cost'
        price_text_visible = page.locator("text=/₹|INR|Cost|Fee/i").is_visible()
        if not price_text_visible:
            print("\n⚠️ UX WARNING: Consultation cost is not displayed in the booking flow!")

        # 2. Complete appointment booking
        # (Locators depend on UI, adjust selector paths as per your exact kiosk buttons)
        page.locator("button:has-text('Confirm Booking')").click()
        page.wait_for_selector("text=Booking Successful")

        # 3. Navigate to Appointments List
        page.goto("https://uat.kamineniportal.pages.dev/appointmentslist")
        
        # 4. Try to cancel/delete the appointment
        cancel_btn = page.locator("button:has-text('Cancel')").first
        cancel_btn.click()
        
        # 5. Monitor the API response for deletion
        # We listen to the network to catch the 404/400 error on delete endpoint
        with page.expect_response("**/api/kiosk/appointments/delete") as response_info:
            page.locator("button:has-text('Confirm Delete')").click()
            
        response = response_info.value
        print(f"\nCancellation API Status Code: {response.status}")
        
        # Assert that the API fails (to catch/prove Bug 01)
        assert response.status == 404 or response.status == 400, \
            f"Expected cancellation API to fail (Bug 01), but got status {response.status}"

        browser.close()