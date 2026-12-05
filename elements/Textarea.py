from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class Textarea(BaseElement):
    def get_locator(self, **kwargs) -> Locator:
        # Получаем локатор textarea
        """
        Здесь мы находим элемент по атрибуту data-testid,
        а затем внутри него ищем тег textarea, выбирая первый элемент.
        Такой подход работы с локаторами специфичен для приложения UI Course,
        но в реальных проектах могут потребоваться другие стратегии.
        :param kwargs:
        :return:
        """
        return super().get_locator(**kwargs).locator('textarea').first

    def fill(self, value: str, **kwargs):
        locator = self.get_locator(**kwargs)
        locator.fill(value)

    def check_have_value(self, value: str, **kwargs):
        locator = self.get_locator(**kwargs)
        expect(locator).to_have_value(value)