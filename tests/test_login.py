from pages.login_page import LoginPage

def test_alif_mobi_open(driver):
    # 1. Переходим прямо на страницу Alif Mobi
    driver.get("https://alif.tj/en/mobi")

    # 2. Инициализируем страницу
    login_page = LoginPage(driver)

    # 3. Проверяем, что в заголовке страницы есть Alif
    assert "Alif" in driver.title