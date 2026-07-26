import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # 1. Настройки браузера Chrome
    chrome_options = Options()
    # Отключаем всплывающие запросы на уведомления
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--window-size=1920,1080")

    # 2. Обязательные аргументы для CI / GitHub Actions (Linux-контейнеры)
    chrome_options.add_argument("--headless=new")  # Запуск без графического окна
    chrome_options.add_argument("--no-sandbox")  # Обход ограничений контейнера
    chrome_options.add_argument("--disable-dev-shm-usage")  # Предотвращение нехватки памяти

    # Автоматически скачивает и настраивает актуальный ChromeDriver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    yield driver
    driver.quit()