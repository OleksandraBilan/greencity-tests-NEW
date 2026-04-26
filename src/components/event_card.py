import allure
from selenium.webdriver.common.by import By

from src.components.base_component import BaseComponent


class EventCard(BaseComponent):
    TITLE = (By.XPATH, ".//p[contains(@class ,'event-name')]")
    MORE_BUTTON = (
        By.XPATH,
        ".//button[contains(text(),'Більше') or contains(text(),'More')]"
    )

    @allure.step("Get event card title")
    def get_title(self):
        return self.get_text(self.TITLE)

    @allure.step("Click More button on event card")
    def click_more(self):
        button = self.find_element(self.MORE_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)