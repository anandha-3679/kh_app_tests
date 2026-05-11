# test_auth_registration.py
import pytest
from playwright.sync_api import sync_playwright

def test_login_and_registration_flow():
    with sync_playwright() as p:
        # Launch browser with DevTools auto-opened
        browser = p.chromium.launch(
            headless=False, 
            args=["--auto-open-devtools-for-tabs"]
        )
        context = browser.new_context()
        page = context.new_page()

        # 1. Navigate to the portal
        page.goto("https://uat.kamineniportal.pages.dev/")
        
        # 2. Enter Phone Number
        phone_input = page.locator("input[type='tel']")
        phone_input.wait_for(state="visible")
        phone_input.fill("7799301372")
        
        # 3. Click Send OTP
        send_otp_btn = page.locator("button:has-text('Send OTP')")
        send_otp_btn.click()
        
        # 4. Pause to manually enter OTP in browser window
        print("\n[PAUSED] Enter the OTP in the browser, then click 'Resume' in the Playwright Panel.")
        page.pause()
        
        # 5. Verify transition to Home screen (No redirect loops!)
        page.wait_for_url("**/home", timeout=5000)
        assert "/home" in page.url, "Login failed! App redirected back to login page."
        
        browser.close()