import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from src.pages.base_page import BasePage
from src.components.header import Header
from src.components.filter_panel import FilterPanel
from src.components.event_card import EventCard


class EventsPage(BasePage):
    URL = "https://www.greencity.cx.ua/#/greenCity/events"

    BODY = (By.TAG_NAME, "body")
    EVENT_CARDS = (By.XPATH, "//mat-card")
    EVENT_DETAILS = (By.XPATH, "//app-event-details")
    FILTER_LABELS = (By.XPATH, "//mat-label")

    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.filter_panel = FilterPanel(driver)

    @allure.step("Open GreenCity events page")
    def open_events_page(self):
        self.open(self.URL)
        self.find_element(self.BODY)

    @allure.step("Get Ukrainian filter labels")
    def get_filter_labels(self):
        return self.filter_panel.get_filter_labels()

    @allure.step("Switch page language to English")
    def switch_language_to_english(self):
        self.header.switch_to_english()

    @allure.step("Wait until filters are translated to English")
    def wait_until_filters_translated(self):
        self.wait_until(
            lambda driver: all(
                "Де" not in element.text and "Час" not in element.text
                for element in driver.find_elements(*self.FILTER_LABELS)
                if element.text.strip()
            )
        )

    @allure.step("Get event cards")
    def get_event_cards(self):
        cards = self.find_elements(self.EVENT_CARDS)
        return [EventCard(self.driver, card) for card in cards]

    @allure.step("Open event details by card index: {index}")
    def open_event_details_by_index(self, index):
        cards = self.get_event_cards()
        card = cards[index]
        title = card.get_title()
        card.click_more()
        self.find_element(self.EVENT_DETAILS)
        return title

    @allure.step("Go back to events page")
    def go_back_to_events_page(self):
        self.driver.back()
        self.find_elements(self.EVENT_CARDS)

    @allure.step("Turn browser network offline")
    def turn_network_offline(self):
        self.driver.execute_cdp_cmd("Network.enable", {})
        self.driver.execute_cdp_cmd(
            "Network.emulateNetworkConditions",
            {
                "offline": True,
                "latency": 0,
                "downloadThroughput": 0,
                "uploadThroughput": 0,
            },
        )

    @allure.step("Refresh page")
    def refresh_page(self):
        self.driver.refresh()

    @allure.step("Get page text")
    def get_page_text(self):
        return self.get_body_text()