import pytest
from playwright.sync_api import sync_playwright

def test_login_otp_flow():
    # 1. Start Playwright and launch a visible Chrome browser
    with sync_playwright() as p:
        # We pass the Chromium flag to auto-open devtools on launch
        browser = p.chromium.launch(
            headless=False, 
            args=["--auto-open-devtools-for-tabs"]
        )
        context = browser.new_context()
        page = context.new_page()

        # 2. Navigate to your web app's login page
        # REPLACE THIS URL with your actual testing link!
        page.goto("https://uat.kamineniportal.pages.dev/")

        # 3. Enter the mobile number
        try:
            page.fill("input[type='tel']", "7799301372") # Put a valid test number here
            page.click("button:has-text('Send OTP')")
        except Exception:
            print("Could not find phone input automatically. Please type it manually in the browser window.")

        # 4. PAUSE EXECUTION
        print("\n=== PLAYWRIGHT PAUSED ===")
        print("1. Enter the OTP in the browser window.")
        print("2. Click 'Verify/Login'.")
        print("3. Watch the DevTools 'Network' and 'Console' tabs for errors!")
        print("4. When you are done investigating, click 'Resume' in the Playwright control panel.")
        
        page.pause()

        # 5. Clean up after you resume/close
        browser.close()