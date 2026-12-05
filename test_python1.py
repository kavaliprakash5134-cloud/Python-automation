from playwright.sync_api import Page, expect


def test_guest_can_place_order(page: Page):
    page.goto("https://demowebshop.tricentis.com")
    expect(page).to_have_title("Demo Web Shop")

    page.get_by_role("link", name="14.1-inch Laptop").first.click()
    expect(page.get_by_role("heading", name="14.1-inch Laptop")).to_be_visible()
    page.locator(".add-to-cart-button").click()
    expect(page.locator(".bar-notification")).to_contain_text("The product has been added")

    page.get_by_role("link", name="Shopping cart").first.click()
    expect(page.locator(".cart-item-row")).to_contain_text("14.1-inch Laptop")
    page.locator("#termsofservice").check()
    page.get_by_role("button", name="Checkout").click()

    if page.get_by_role("button", name="Checkout as Guest").is_visible():
        page.get_by_role("button", name="Checkout as Guest").click()

    page.locator("#BillingNewAddress_FirstName").fill("Test")
    page.locator("#BillingNewAddress_LastName").fill("Customer")
    page.locator("#BillingNewAddress_Email").fill("test.customer@example.com")
    page.locator("#BillingNewAddress_CountryId").select_option(label="United States")
    page.locator("#BillingNewAddress_StateProvinceId").select_option(label="Wisconsin")
    page.locator("#BillingNewAddress_City").fill("Madison")
    page.locator("#BillingNewAddress_Address1").fill("123 Test Street")
    page.locator("#BillingNewAddress_ZipPostalCode").fill("53703")
    page.locator("#BillingNewAddress_PhoneNumber").fill("5551234567")
    page.locator("#billing-buttons-container .new-address-next-step-button").click()

    page.locator("#shipping-buttons-container .new-address-next-step-button").click()
    page.locator("#shipping-method-buttons-container .shipping-method-next-step-button").click()
    page.locator("#payment-method-buttons-container .payment-method-next-step-button").click()
    page.locator("#payment-info-buttons-container .payment-info-next-step-button").click()
    page.locator("#confirm-order-buttons-container .confirm-order-next-step-button").click()

    expect(page.get_by_role("heading", name="Thank you")).to_be_visible()
    expect(page.get_by_text("Your order has been successfully processed!")).to_be_visible()
    expect(page.get_by_role("link", name="Click here for order details.")).to_be_visible()
    page.get_by_role("button", name="Continue").click()
    expect(page).to_have_url("https://demowebshop.tricentis.com/")