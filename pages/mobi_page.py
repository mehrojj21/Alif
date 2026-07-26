from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC


class MobiPage(BasePage):
    # === Локаторы ===
    DOWNLOAD_BUTTON = (
        By.XPATH,
        "(//a[contains(@href, 'alf.tj') or contains(., 'Скачать')])[1]",
    )

    LANG_DROPDOWN = (By.XPATH, "//button[@aria-haspopup='menu']")
    LANG_TJ_OPTION = (By.XPATH, "//div[@role='menu']//*[text()='Тоҷ']")
    LANG_RU_OPTION = (By.XPATH, "//div[@role='menu']//*[text()='Рус']")
    LANG_ENG_OPTION = (By.XPATH, "//div[@role='menu']//*[text()='Eng']")

    NAV_CARDS = (By.XPATH, "(//a[@href='/ru/cards'])[2]")
    NAV_SALOM = (By.XPATH, "(//a[@href='/ru/salom'])[2]")
    NAV_TRANSFERS = (By.XPATH, "(//a[@href='/ru/intiqol'])[2]")

    # Вкладка «Корти милли» и кнопка «Подробнее»
    TAB_MILLI = (By.XPATH, "//a[@href='/ru/cards/milli']")
    MORE_DETAILS_MILLI_BTN = (By.XPATH, "//a[@href='/ru/cards/korti-milli']")

    # Кнопка «Узнать больше» в блоке «Переводы в США» (Точный XPath по родителю)
    USA_TRANSFERS_BTN = (
        By.XPATH,
        "//a[@aria-label='Узнать больше' and contains(@href, '/usa')]",
    )

    # Раздел «Салом» и партнёры
    SALOM_PARTNERS_CARD = (
        By.XPATH,
        "//h2[contains(text(), 'Более 3 000 заведений')]",
    )
    PAYKAR_PARTNER_CARD = (By.XPATH, "//a[@href='/partners/paykar']")

    def __init__(self, driver):
        super().__init__(driver)

    # === Действия с языком и базовыми кнопками ===
    def click_download(self):
        self.js_click(self.DOWNLOAD_BUTTON)

    def switch_language_to_ru(self):
        self.click(self.LANG_DROPDOWN)
        self.click(self.LANG_RU_OPTION)
        self.wait.until(EC.url_contains("/ru/"))

    def switch_language_to_tj(self):
        self.click(self.LANG_DROPDOWN)
        self.click(self.LANG_TJ_OPTION)
        self.wait.until(EC.url_contains("/tj/"))

    def switch_language_to_eng(self):
        self.click(self.LANG_DROPDOWN)
        self.click(self.LANG_ENG_OPTION)
        self.wait.until(EC.url_contains("/en/"))

    # === Проверки видимости элементов ===
    def is_cards_nav_visible(self):
        return self.find_element(self.NAV_CARDS).is_displayed()

    def is_salom_nav_visible(self):
        return self.find_element(self.NAV_SALOM).is_displayed()

    def is_transfers_nav_visible(self):
        return self.find_element(self.NAV_TRANSFERS).is_displayed()

    def is_more_details_milli_visible(self):
        return self.find_element(self.MORE_DETAILS_MILLI_BTN).is_displayed()

    def is_salom_partners_card_visible(self):
        return self.find_element(self.SALOM_PARTNERS_CARD).is_displayed()

    def is_paykar_partner_visible(self):
        return self.find_element(self.PAYKAR_PARTNER_CARD).is_displayed()

    def is_usa_transfers_btn_visible(self):
        element = self.scroll_to_element(self.USA_TRANSFERS_BTN)
        return element is not None and "/usa" in element.get_attribute("href")

    def click_usa_transfers(self):
        element = self.scroll_to_element(self.USA_TRANSFERS_BTN)
        target_url = element.get_attribute("href")

        # Если у тега есть прямой href — совершаем гарантированный переход
        if target_url:
            self.driver.get(target_url)
        else:
            self.driver.execute_script("arguments[0].click();", element)

    # === Навигация и клики ===
    def click_cards(self):
        self.click(self.NAV_CARDS)

    def click_salom(self):
        self.click(self.NAV_SALOM)

    def click_transfers(self):
        self.click(self.NAV_TRANSFERS)

    # === Клики внутри раздела Корти Милли ===
    def click_milli_tab(self):
        self.click(self.TAB_MILLI)

    def click_more_details_milli(self):
        self.click(self.MORE_DETAILS_MILLI_BTN)

    # === Клики внутри раздела Салом ===
    def click_salom_partners_card(self):
        self.js_click(self.SALOM_PARTNERS_CARD)

    def click_paykar_partner(self):
        self.js_click(self.PAYKAR_PARTNER_CARD)