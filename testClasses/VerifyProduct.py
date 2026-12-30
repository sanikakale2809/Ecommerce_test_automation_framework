from PageClasses.Home import HomePage
from PageClasses.Product import ProductsPage
from Utility.utility import CommonFunction


class TestProducts:
    logger = CommonFunction.loggen()

    def test_VerifyProducts(self, setup):
        driver = setup
        self.logger.info("********** Verify Products Test Started **********")

        # Step 1, 2 and 3: Launch browser, navigate URL and verify Home Page
        homeobj = HomePage(driver)

        if "Automation Exercise" in driver.title:
            assert True
            self.logger.info("Home Page displayed successfully")
        else:
            self.logger.error("Home Page verification failed")
            CommonFunction.captureSS(driver, "VerifyProducts")
            assert False

        # Step 4: Click Products button
        productsobj = ProductsPage(driver)
        productsobj.clickProducts()
        self.logger.info("Clicked on Products button")

        # Step 5: Verify All Products page
        acttext = productsobj.getAllProductsText()
        exptext = "ALL PRODUCTS"

        if acttext.upper() == exptext:
            assert True
            self.logger.info("All Products page verified successfully")
        else:
            self.logger.error("All Products page verification failed")
            CommonFunction.captureSS(driver, "VerifyProducts")
            assert False

        # Step 6: Verify products list is visible
        if productsobj.verifyProductsList():
            assert True
            self.logger.info("Products list is visible")
        else:
            self.logger.error("Products list is not visible")
            CommonFunction.captureSS(driver, "VerifyProducts")
            assert False

        # Step 7: Click View Product of first product
        productsobj.clickViewProduct()
        self.logger.info("Clicked View Product of first product")

        # Step 8: Verify Product Details page
        actProductName = productsobj.getProductName()

        if actProductName:
            assert True
            self.logger.info("Product details page opened successfully")
        else:
            self.logger.error("Product details page verification failed")
            CommonFunction.captureSS(driver, "VerifyProducts")
            assert False

        # Step 9: Verify product details
        productName = productsobj.getProductName()
        category = productsobj.getCategory()
        price = productsobj.getPrice()
        availability = productsobj.getAvailability()
        condition = productsobj.getCondition()
        brand = productsobj.getBrand()

        self.logger.info("Product Name: " + productName)
        self.logger.info("Category: " + category)
        self.logger.info("Price: " + price)
        self.logger.info("Availability: " + availability)
        self.logger.info("Condition: " + condition)
        self.logger.info("Brand: " + brand)

        if productName and category and price and availability and condition and brand:
            assert True
            self.logger.info("All product details verified successfully")
        else:
            self.logger.error("Product details verification failed")
            CommonFunction.captureSS(driver, "VerifyProducts")
            assert False

        self.logger.info("********** Verify Products Test Completed Successfully **********")