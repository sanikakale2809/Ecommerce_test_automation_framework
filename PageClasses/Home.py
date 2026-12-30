from selenium.webdriver.common.by import By

class HomePage:

    __title="(//span[text()='Automation'])[3]"
    __SignLgnBtn="//a[text()=' Signup / Login']"
    __LogOutBtn="//*[@id='header']/div/div/div/div[2]/div/ul/li[4]/a"
    __contactBtn="//a[text()=' Contact us']"
    __TestCasesBtn="(//button[text()='Test Cases'])[1]"


    def __init__(self,driver):
        self.driver=driver

    def getTitle(self):
        actTitle=self.driver.find_element(By.XPATH,self.__title).text
        return actTitle

    def clickSignUpLgnBtn(self):
        self.driver.find_element(By.XPATH,self.__SignLgnBtn).click()

    def clicklogout(self):
        self.driver.find_element(By.XPATH,self.__LogOutBtn).click()

    def clickContact(self):
        self.driver.find_element(By.XPATH,self.__contactBtn).click()

    def clckTestCases(self):
        self.driver.find_element(By.XPATH,self.__TestCasesBtn).click()