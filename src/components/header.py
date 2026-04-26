import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.components.base_component import BaseComponent


class Header(BaseComponent):
    LANGUAGE_BUTTON_UK = (By.XPATH, "//span[normalize-space()='Uk']")
    LANGUAGE_OPTION_EN = (By.XPATH, "//span[normalize-space()='En']")

    @allure.step("Switch language from Ukrainian to English")
    def switch_to_english(self):
        self.wait.until(EC.element_to_be_clickable(self.LANGUAGE_BUTTON_UK)).click()
        self.wait.until(EC.element_to_be_clickable(self.LANGUAGE_OPTION_EN)).click()