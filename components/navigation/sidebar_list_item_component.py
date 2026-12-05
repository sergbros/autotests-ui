from typing import Pattern

import allure
from playwright.sync_api import Page, expect

from components.base_component import BaseComponent
from elements.button import Button
from elements.icon import Icon
from elements.text import Text


class SidebarListItemComponent(BaseComponent):
    # Принимаем идентификатор компонента, например dashboard
    def __init__(self, page: Page, identifier: str):
        super().__init__(page)

        # Формируем локаторы динамически
        self.icon = Icon(page, f'{identifier}-drawer-list-item-icon', 'Icon')
        self.title = Text(page, f'{identifier}-drawer-list-item-title-text', 'Title')
        self.button = Button(page, f'{identifier}-drawer-list-item-button', 'Button')

    @allure.step('Check visible "{title}" sidebar list item')  # Добавили allure шаг
    def check_visible(self, title: str):
        self.icon.check_visible()

        self.title.check_visible()
        self.title.check_have_text(title)

        self.button.check_visible()

    """
    Для метода navigate в компоненте SidebarListItemComponent мы не добавляли allure.step. В этом нет необходимости,
    так как внутри компонента мы не знаем точно, как он будет называться или как использоваться внутри Sidebar. 
    По этой причине мы добавляем более конкретную информацию на уровень SidebarComponent, где используется метод navigate. 
    Это гарантирует, что шаги в отчете будут отображаться четко и корректно.
    """
    def navigate(self, expected_url: Pattern[str]):
        self.button.click()
        self.check_current_url(expected_url)
