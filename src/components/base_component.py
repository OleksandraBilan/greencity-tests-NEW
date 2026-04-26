from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BaseComponent:
    def __init__(self, driver, root=None, timeout=15):
        self.driver = driver
        self.root = root
        self.wait = WebDriverWait(driver, timeout)

    def find_element(self, locator):
        if self.root:
            return self.root.find_element(*locator)
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        if self.root:
            return self.root.find_elements(*locator)
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def get_text(self, locator):
        return self.find_element(locator).text.strip()