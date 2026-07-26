import time
from pages.mobi_page import MobiPage


def test_mobi_page_flow(driver):
    # 1. Открываем страницу
    driver.get("https://alif.tj/en/mobi")
    mobi_page = MobiPage(driver)

    # 2. Переключаем язык на русский
    mobi_page.switch_language_to_ru()

    # 3. Проверяем отображение пунктов меню
    assert (
        mobi_page.is_cards_nav_visible()
    ), "Элемент 'Карты' не отображается в меню!"
    time.sleep(2)

    assert (
        mobi_page.is_salom_nav_visible()
    ), "Элемент 'Салом' не отображается в меню!"
    time.sleep(2)

    assert (
        mobi_page.is_transfers_nav_visible()
    ), "Элемент 'Переводы' не отображается в меню!"
    time.sleep(2)

    # 4. Переход в «Карты» -> «Корти милли» -> «Подробнее»
    mobi_page.click_cards()
    assert (
        "/cards" in driver.current_url
    ), "Не удалось перейти в раздел 'Карты'!"
    time.sleep(2)

    mobi_page.click_milli_tab()
    assert (
        mobi_page.is_more_details_milli_visible()
    ), "Кнопка 'Подробнее' для Корти Милли не отображается!"
    time.sleep(2)

    mobi_page.click_more_details_milli()
    assert (
        "/cards/korti-milli" in driver.current_url
    ), "Не удалось перейти на страницу деталей 'Корти милли'!"
    time.sleep(2)

    # 5. Переход в «Салом» -> «3000+ заведений» -> Партнёр «Пайкар»
    driver.get("https://alif.tj/ru/mobi")
    mobi_page.click_salom()
    assert (
        "/salom" in driver.current_url
    ), "Не удалось перейти в раздел 'Салом'!"
    time.sleep(2)

    assert (
        mobi_page.is_salom_partners_card_visible()
    ), "Карточка 'Более 3 000 заведений' не отображается!"
    time.sleep(2)

    mobi_page.click_salom_partners_card()
    time.sleep(2)

    assert (
        mobi_page.is_paykar_partner_visible()
    ), "Карточка партнера 'Пайкар' не отображается в списке!"

    mobi_page.click_paykar_partner()
    assert (
        "/partners/paykar" in driver.current_url
    ), "Не удалось открыть страницу партнера 'Пайкар'!"
    time.sleep(2)

    # 6. Переход в раздел «Переводы»
    driver.get("https://alif.tj/ru/mobi")
    mobi_page.click_transfers()
    time.sleep(2)

    assert (
        "/intiqol" in driver.current_url
    ), "Не удалось перейти в раздел 'Переводы'!"
    time.sleep(2)

    assert (
        mobi_page.is_usa_transfers_btn_visible()
    ), "Кнопка 'Узнать больше' для переводов в США не отображается!"

    mobi_page.click_usa_transfers()
    time.sleep(2)

    assert (
        "/usa" in driver.current_url
    ), f"Не удалось перейти на страницу 'Переводы в США'! Текущий URL: {driver.current_url}"

    # 7. Возвращаемся и нажимаем «Скачать»
    driver.get("https://alif.tj/ru/mobi")
    mobi_page.click_download()