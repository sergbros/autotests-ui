from playwright.sync_api import Locator, expect

from elements.base_element import BaseElement


class Input(BaseElement):
    def get_locator(self, **kwargs) -> Locator:
        """
        Сначала мы находим элемент по атрибуту data-testid,
        а затем внутри него — конкретный тег input.
        Именно поэтому мы переопределяем метод get_locator,
        чтобы добавить .locator('input') к локатору,
        найденному с помощью super().get_locator()
        :param kwargs:
        :return:
        """
        return super().get_locator(**kwargs).locator('input')

    def fill(self, value: str, **kwargs):
        locator = self.get_locator(**kwargs)
        locator.fill(value)

    def check_have_value(self, value: str, **kwargs):
        locator = self.get_locator(**kwargs)
        expect(locator).to_have_value(value)