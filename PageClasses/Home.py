from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:

    __title="(//span[text()='Automation'])[3]"
    __SignLgnBtn="//a[text()=' Signup / Login']"
    __LogOutBtn="//*[@id='header']/div/div/div/div[2]/div/ul/li[4]/a"
    __contactBtn="//a[text()=' Contact us']"
    __TestCasesBtn="(//button[text()='Test Cases'])[1]"
    __footer="//footer[@id='footer']"
    __Subtext="//h2[text()='Subscription']"
    __EmailAdd="//input[@id='susbscribe_email']"
    __arrow="//i[@class='fa fa-arrow-circle-o-right']"
    __SuccessMsg = "//div[contains(text(),'You have been successfully subscribed!')]"
    __cartBtn="(//a[@href='/view_cart'])[1]"

    def __init__(self,driver):
        self.driver=driver
        self.wait = WebDriverWait(driver, 10)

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

    def scrolltoFooter(self):
       footer=self.driver.find_element(By.XPATH,self.__footer)
       ActionChains(self.driver).move_to_element(footer).perform()


    def getsubtext(self):
        actSubtext=self.driver.find_element(By.XPATH,self.__Subtext)
        return actSubtext.text


    def enterEmailAdd(self,EValue):
        self.driver.find_element(By.XPATH,self.__EmailAdd).send_keys(EValue)


    def clickarrow(self):
        self.driver.find_element(By.XPATH,self.__arrow).click()

    def getsuccessmsg(self):
        acttext = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__SuccessMsg))
        ).text
        return acttext.strip()

    def clickcartBtn(self):
        self.driver.find_element(By.XPATH, self.__cartBtn).click()