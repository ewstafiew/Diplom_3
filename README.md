# Diplom_3

UI-тесты учебного приложения Stellar Burgers с Page Object Model, Selenium и Allure.

## Установка

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Для запуска нужны Google Chrome и Mozilla Firefox. Selenium Manager автоматически подбирает драйверы.

## Запуск тестов

Все тесты в Chrome и Firefox с сохранением Allure-результатов:

```bash
pytest --alluredir=allure_results
```

Только один браузер во время отладки:

```bash
BROWSERS=chrome pytest --alluredir=allure_results
BROWSERS=firefox pytest --alluredir=allure_results
```

Запуск без открытия окон браузера:

```bash
HEADLESS=1 pytest --alluredir=allure_results
```

Просмотр Allure-отчёта:

```bash
allure serve allure_results
```
