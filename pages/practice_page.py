import pytest
from playwright.sync_api import Page


class PracticePage:

    URL = "https://testautomationpractice.blogspot.com/"

    def __init__(self, page:Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL, wait_until="domcontentloaded")

        # Blogspot is hosted by Google, which sometimes rate-limits CI runner IPs
        # and redirects to a CAPTCHA page (google.com/sorry, HTTP 429).
        # That is an environment problem, not a product failure, so skip instead of fail.
        if "google.com/sorry" in self.page.url:
            pytest.skip("Practice site blocked by Google rate limiting (CAPTCHA page) for this IP")

    def select_product(self,product_name:str):
        row = self.page.locator("#productTable tr").filter(has_text=product_name)
        checkbox = row.get_by_role("checkbox")
        checkbox.click()
        return checkbox

    def go_to_page(self, page_number: str):
        self.page.locator("#pagination").get_by_role("link",name=page_number).click()
