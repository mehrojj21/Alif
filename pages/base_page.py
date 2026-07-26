from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            10,
            ignored_exceptions=(StaleElementReferenceException,),
        )

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def scroll_to_element(self, locator):
        """Скроллит страницу до элемента так, чтобы он встал по центру."""
        element = self.wait.until(EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        return element

    def js_click(self, locator):
        """Клик через JS — сначала скроллит к элементу, затем кликает."""
        element = self.scroll_to_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def find_element(self, locator):
        # Сначала подскролливаем, чтобы элемент гарантированно попал во viewport и стал visible
        self.scroll_to_element(locator)
        return self.wait.until(EC.visibility_of_element_located(locator))