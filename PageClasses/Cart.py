from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    __Product1Name = "(//td[@class='cart_description']//a)[1]"
    __Product2Name = "(//td[@class='cart_description']//a)[2]"
    __Product1Price = "(//td[@class='cart_price']//p)[1]"
    __Product2Price = "(//td[@class='cart_price']//p)[2]"
    __Product1Quantity = "(//td[@class='cart_quantity']//button)[1]"
    __Product2Quantity = "(//td[@class='cart_quantity']//button)[2]"
    __Product1Total = "(//td[@class='cart_total']//p)[1]"
    __Product2Total = "(//td[@class='cart_total']//p)[2]"
    __footer = "//footer[@id='footer']"
    __Subtext = "//h2[text()='Subscription']"
    __EmailAdd = "//input[@id='susbscribe_email']"
    __arrow = "//i[@class='fa fa-arrow-circle-o-right']"
    __SuccessMsg = "//div[contains(text(),'You have been successfully subscribed!')]"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def getProduct1Name(self):
        return self.driver.find_element(By.XPATH, self.__Product1Name).text

    def getProduct2Name(self):
        return self.driver.find_element(By.XPATH, self.__Product2Name).text

    def getProduct1Price(self):
        return self.driver.find_element(By.XPATH, self.__Product1Price).text

    def getProduct2Price(self):
        return self.driver.find_element(By.XPATH, self.__Product2Price).text

    def getProduct1Quantity(self):
        return self.driver.find_element(By.XPATH, self.__Product1Quantity).text

    def getProduct2Quantity(self):
        return self.driver.find_element(By.XPATH, self.__Product2Quantity).text

    def getProduct1Total(self):
        return self.driver.find_element(By.XPATH, self.__Product1Total).text

    def getProduct2Total(self):
        return self.driver.find_element(By.XPATH, self.__Product2Total).text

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

