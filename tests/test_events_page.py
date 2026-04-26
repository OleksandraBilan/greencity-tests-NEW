import allure

from src.pages.events_page import EventsPage


@allure.feature("GreenCity Events Page")
class TestEventsPage:

    @allure.story("Filters are translated after switching language to English")
    def test_language_switch_filters_translation(self, driver):
        events_page = EventsPage(driver)
        events_page.open_events_page()

        ua_texts = events_page.get_filter_labels()

        events_page.switch_language_to_english()
        events_page.wait_until_filters_translated()

        en_texts = events_page.get_filter_labels()

        expected_translation = {
            "Де?": "Where?",
            "Час події": "Event time",
            "Статус": "Status",
            "Тип події": "Event type",
            "Дати": "Dates",
        }

        for index, ua_text in enumerate(ua_texts):
            if ua_text in expected_translation:
                actual_en = en_texts[index]
                expected_en = expected_translation[ua_text]

                assert actual_en == expected_en, (
                    f"Wrong translation: '{ua_text}' → '{actual_en}', "
                    f"expected '{expected_en}'"
                )

    @allure.story("Event details page contains selected event title")
    def test_event_details_after_click_more(self, driver):
        events_page = EventsPage(driver)
        events_page.open_events_page()

        cards = events_page.get_event_cards()
        cards_count = min(5, len(cards))

        for index in range(cards_count):
            event_title = events_page.open_event_details_by_index(index)
            details_text = events_page.get_page_text()

            assert event_title in details_text, (
                f"Event '{event_title}' is not shown on details page"
            )

            events_page.go_back_to_events_page()

    @allure.story("Page shows error or browser message when internet is disabled")
    def test_no_internet_behavior(self, driver):
        events_page = EventsPage(driver)
        events_page.open_events_page()

        events_page.turn_network_offline()
        events_page.refresh_page()

        page_text = events_page.get_page_text().lower()
        page_source = driver.page_source

        assert (
            "інтернет" in page_text
            or "internet" in page_text
            or "err_internet_disconnected" in page_source.lower()
        ), "Page does not show message about missing internet connection"