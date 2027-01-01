from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class ProductsPage:

    __ProductsBtn = "//a[@href='/products']"
    __AllProducts = "//h2[text()='All Products']"
    __ProductList = "//div[@class='features_items']"
    __ViewProduct = "(//a[text()='View Product'])[1]"
    __SearchInput = "//input[@id='search_product']"
    __SearchBtn = "//button[@id='submit_search']"
    __SearchedProductsText = "//h2[text()='Searched Products']"
    __ProductList = "//div[@class='productinfo text-center']"
    __AddToCart1="(//a[@data-product-id=1])[1]"
    __AddToCart2 = "(//a[@data-product-id=2])[1]"
    __ContinueShopping="//button[text()='Continue Shopping']"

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


    def enterProductName(self,productName):
        self.driver.find_element(By.XPATH, self.__ProductName).send_keys(productName)


    # Enter product name in search field
    def enterProductName(self, productName):
        self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, self.__SearchInput)
            )
        ).send_keys(productName)

    # Click Search button
    def clickSearch(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__SearchBtn))
        ).click()

    # Get Searched Products heading
    def getSearchedProductsText(self):
        acttext = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, self.__SearchedProductsText)
            )
        ).text
        return acttext

    # Get searched products list
    def getSearchedProducts(self):
        products = self.wait.until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, self.__ProductList)
            )
        )
        return products

    # Verify searched product name
    def verifyProductName(self, productName):
        products = self.getSearchedProducts()

        for product in products:
            if productName.lower() in product.text.lower():
                return True

        return False

    def ClickAddToCart1(self):
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__AddToCart1))
        )
        ActionChains(self.driver).move_to_element(element).click().perform()

    def ClickAddToCart2(self):
        element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__AddToCart2))
        )
        ActionChains(self.driver).move_to_element(element).click().perform()


    def ClickContinueShopping(self):
        self.driver.find_element(By.XPATH, self.__ContinueShopping).click()