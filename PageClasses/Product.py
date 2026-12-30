from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    __ProductsBtn = "//a[@href='/products']"
    __AllProducts = "//h2[text()='All Products']"
    __ProductList = "//div[@class='features_items']"
    __ViewProduct = "(//a[text()='View Product'])[1]"

    __ProductName = "//div[@class='product-information']/h2"
    __Category = "//div[@class='product-information']/p[1]"
    __Price = "//div[@class='product-information']/span/span"
    __Availability = "//div[@class='product-information']/p[2]"
    __Condition = "//div[@class='product-information']/p[3]"
    __Brand = "//div[@class='product-information']/p[4]"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def clickProducts(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__ProductsBtn))
        ).click()

    def getAllProductsText(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__AllProducts))
        ).text

    def verifyProductsList(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__ProductList))
        ).is_displayed()

    def clickViewProduct(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__ViewProduct))
        ).click()

    def getProductName(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__ProductName))
        ).text

    def getCategory(self):
        return self.driver.find_element(By.XPATH, self.__Category).text

    def getPrice(self):
        return self.driver.find_element(By.XPATH, self.__Price).text

    def getAvailability(self):
        return self.driver.find_element(By.XPATH, self.__Availability).text

    def getCondition(self):
        return self.driver.find_element(By.XPATH, self.__Condition).text

    def getBrand(self):
        return self.driver.find_element(By.XPATH, self.__Brand).text