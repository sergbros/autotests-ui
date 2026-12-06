from enum import Enum

class AppRoute(str, Enum):
    # роуты начинаются с точки для корректной работы Playwright.
    LOGIN = "./#/auth/login"
    REGISTRATION = "./#/auth/registration"
    DASHBOARD = "./#/dashboard"
    # Добавьте все остальные маршруты