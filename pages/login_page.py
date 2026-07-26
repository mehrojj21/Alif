from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    # Локаторы для формы входа Alif
    PHONE_INPUT = (By.XPATH, "//input[@type='tel' or @name='phone']")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def enter_phone(self, phone_number):
        self.find_element(self.PHONE_INPUT).send_keys(phone_number)

    def click_submit(self):
        self.click(self.SUBMIT_BUTTON)