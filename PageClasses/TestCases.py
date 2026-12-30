from selenium.webdriver.common.by import By

class TestCasesPage:

    __TestCasesText="//b[text()='Test Cases']"

    def __init__(self,driver):
        self.driver=driver


    def getText(self):
        acttext=self.driver.find_element(By.XPATH,self.__TestCasesText).text
        return acttext
