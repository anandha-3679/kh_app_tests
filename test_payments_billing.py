# test_payments_billing.py
import pytest
from playwright.sync_api import sync_playwright

def test_unbilled_orders_and_upi_payment():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Log in and head directly to Unbilled screen
        page.goto("https://uat.kamineniportal.pages.dev/")
        print("\n[PAUSED] Log in and go to 'Unbilled Orders' / 'Billing', then Resume.")
        page.pause()

        # 1. Verify Medicine Billing state (Default empty CPOE drug lists)
        medicine_table_text = page.locator(".MuiPaper-root").inner_text()
        if "no medicines to bill" in medicine_table_text.lower() or "no prescriptions" in medicine_table_text.lower():
            print("\n✅ Medicine flow working: No prescriptions currently active from Doctor's portal.")

        # 2. Locate and trigger the UPI Payment Option
        upi_button = page.locator("button:has-text('UPI')")
        upi_button.wait_for(state="visible")
        
        # We listen for console logs because the UPI protocol error will fire in console
        console_errors = []
        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        
        # Click the UPI pay button
        upi_button.click()
        page.wait_for_timeout(3000) # Wait 3 seconds for protocol handler to fire
        
        # 3. Check for deep-link handler crash (Bug 03)
        upi_error_found = any("Failed to launch 'upi://pay" in err for err in console_errors)
        
        assert upi_error_found, \
            "Expected a deep-link launch handler error on desktop, but none was recorded."
        print("\n✅ Capture successful: Desktop browser threw protocol mismatch error for upi:// link.")

        browser.close()