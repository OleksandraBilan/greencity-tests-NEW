import allure
from selenium.webdriver.common.by import By

from src.components.base_component import BaseComponent


class FilterPanel(BaseComponent):
    FILTER_LABELS = (By.XPATH, "//mat-label")

    @allure.step("Get filter labels text")
    def get_filter_labels(self):
        labels = self.find_elements(self.FILTER_LABELS)
        return [label.text.strip() for label in labels if label.text.strip()]