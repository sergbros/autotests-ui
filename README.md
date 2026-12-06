# UI Course Automation Tests

Этот проект реализует автоматизированные тесты для [UI Course Test Application](https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login). The
tests are written using **Python**, **Pytest**, **Allure** and **Playwright**. Тесты написаны с использованием Python, Pytest, Allure и Playwright. Исходный код тестового приложения доступен на [GitHub](https://github.com/Nikita-Filonov/qa-automation-engineer-ui-course).

## Обзор проекта

Цель этого проекта — автоматизация тестирования приложения UI Course. Автоматизированные тесты проверяют различные функциональные возможности приложения, чтобы обеспечить его стабильность и корректность. Структура проекта следует лучшим практикам организации тестового кода с понятными и поддерживаемыми скриптами.

### Запуск тестов с генерацией отчёта Allure

Чтобы запустить тесты и сгенерировать отчёт Allure, используйте следующую команду:

```bash
pytest -m "regression" --alluredir=./allure-results
```

Эта команда выполнит все тесты в проекте и отобразит результаты в терминале.

### Просмотр отчёта Allure

После выполнения тестов вы можете сгенерировать и просмотреть отчёт Allure с помощью:

```bash
allure serve allure-results
```

Эта команда откроет отчёт Allure в вашем браузере по умолчанию.
