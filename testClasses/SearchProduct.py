
from PageClasses.Product import ProductsPage
from PageClasses.Home import HomePage
from Utility.utility import CommonFunction


class TestSearchProduct:

    logger = CommonFunction.loggen()

    def test_SearchProduct(self, setup):

        driver = setup
        self.logger.info("********** Search Product Test Started **********")

        # Step 1: Verify Home Page
        homeobj = HomePage(driver)
        actTitle = driver.title
        exptitle = "Automation Exercise"

        if actTitle == exptitle:
            self.logger.info("Home Page verified successfully")
        else:
            self.logger.error("Home Page verification failed")
            CommonFunction.captureSS(driver, "SearchProduct")
            assert False

        # Step 2: Click Products button
        productsobj = ProductsPage(driver)
        productsobj.clickProducts()
        self.logger.info("Clicked on Products button")

        # Step 3: Verify ALL PRODUCTS page
        acttext = productsobj.getAllProductsText()
        exptext = "ALL PRODUCTS"

        if acttext == exptext:
            self.logger.info("ALL PRODUCTS page verified successfully")
        else:
            self.logger.error("ALL PRODUCTS page verification failed")
            CommonFunction.captureSS(driver, "SearchProduct")
            assert False

        # Step 4: Enter product name
        productName = "Blue Top"
        productsobj.enterProductName(productName)
        self.logger.info("Entered product name in search field")

        # Step 5: Click Search button
        productsobj.clickSearch()
        self.logger.info("Clicked on Search button")

        # Step 6: Verify SEARCHED PRODUCTS heading
        acttext = productsobj.getSearchedProductsText()
        exptext = "SEARCHED PRODUCTS"

        if acttext == exptext:
            self.logger.info("SEARCHED PRODUCTS heading verified successfully")
        else:
            self.logger.error("SEARCHED PRODUCTS heading verification failed")
            CommonFunction.captureSS(driver, "SearchProduct")
            assert False

        # Step 7: Verify searched products are visible
        products = productsobj.getSearchedProducts()

        if len(products) > 0:
            self.logger.info(
                f"Searched products displayed successfully. Total products: {len(products)}"
            )
        else:
            self.logger.error("Searched products are not visible")
            CommonFunction.captureSS(driver, "SearchProduct")
            assert False

        # Step 8: Verify searched product name
        if productsobj.verifyProductName(productName):
            self.logger.info("Searched product verified successfully")
        else:
            self.logger.error("Searched product verification failed")
            CommonFunction.captureSS(driver, "SearchProduct")
            assert False

        self.logger.info("********** Search Product Test Completed Successfully **********")
