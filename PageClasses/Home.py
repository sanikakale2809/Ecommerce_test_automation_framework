from selenium.webdriver.common.by import By

class HomePage:

    __title="(//span[text()='Automation'])[3]"
    __SignLgnBtn="//a[text()=' Signup / Login']"


    def __init__(self,driver):
        self.driver=driver

    def getTitle(self):
        actTitle=self.driver.find_element(By.XPATH,self.__title).text
        return actTitle

    def clickSignUpLgnBtn(self):
        self.driver.find_element(By.XPATH,self.__SignLgnBtn).click()
        