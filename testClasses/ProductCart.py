
from PageClasses.Home import HomePage
from PageClasses.Product import ProductsPage
from PageClasses.Cart import CartPage
from Utility.utility import CommonFunction


class TestAddProduct:
    logger = CommonFunction.loggen()

    def test_AddProduct(self, setup):
        driver = setup

        self.logger.info("********** Add Products to Cart Test Started **********")

        # Step 1: Launch browser and verify Home Page
        homeobj = HomePage(driver)
        actTitle = driver.title
        exptitle = "Automation Exercise"

        if actTitle == exptitle:
            self.logger.info("Step 1: Home Page verified successfully")
        else:
            self.logger.error("Step 1: Home Page verification failed")
            CommonFunction.captureSS(driver, "AddProductsToCart")
            assert False

        # Step 2: Click Products button
        productsobj = ProductsPage(driver)
        productsobj.clickProducts()
        self.logger.info("Step 2: Clicked on Products button")

        # Step 3: Click Add to Cart for first product
        productsobj.ClickAddToCart1()
        self.logger.info("Step 3: Clicked on Add to Cart button for first product")

        # Step 4: Click Continue Shopping button
        productsobj.ClickContinueShopping()
        self.logger.info("Step 4: Clicked on Continue Shopping button")

        # Step 5: Click Add to Cart for second product
        productsobj.ClickAddToCart2()
        self.logger.info("Step 5: Clicked on Add to Cart button for second product")

        # Step 6: Open Cart page
        productsobj.ClickContinueShopping()
        self.logger.info("Step 6: Clicked on Cart button and opened Cart page")

        homeobj.clickcartBtn()


        cartobj = CartPage(driver)

        # Step 7: Verify both products are added to Cart
        actproduct1 = cartobj.getProduct1Name()
        expproduct1 = "Blue Top"

        actproduct2 = cartobj.getProduct2Name()
        expproduct2 = "Men Tshirt"

        if actproduct1 == expproduct1 and actproduct2 == expproduct2:
            self.logger.info("Step 7: Both products are added to Cart successfully")
        else:
            self.logger.error("Step 7: Product verification failed")
            self.logger.error(f"Actual Product 1: {actproduct1}")
            self.logger.error(f"Actual Product 2: {actproduct2}")
            CommonFunction.captureSS(driver, "AddProductsToCart")
            assert False

        # Step 8: Verify product prices
        actprice1 = cartobj.getProduct1Price()
        expprice1 = "Rs. 500"

        actprice2 = cartobj.getProduct2Price()
        expprice2 = "Rs. 400"

        if actprice1 == expprice1 and actprice2 == expprice2:
            self.logger.info("Step 8: Product prices verified successfully")
        else:
            self.logger.error("Step 8: Product price verification failed")
            CommonFunction.captureSS(driver, "AddProductsToCart")
            assert False

        # Step 9: Verify product quantities
        actquantity1 = cartobj.getProduct1Quantity()
        expquantity1 = "1"

        actquantity2 = cartobj.getProduct2Quantity()
        expquantity2 = "1"

        if actquantity1 == expquantity1 and actquantity2 == expquantity2:
            self.logger.info("Step 9: Product quantities verified successfully")
        else:
            self.logger.error("Step 9: Product quantity verification failed")
            CommonFunction.captureSS(driver, "AddProductsToCart")
            assert False

        # Step 10: Verify product total prices
        acttotal1 = cartobj.getProduct1Total()
        exptotal1 = "Rs. 500"

        acttotal2 = cartobj.getProduct2Total()
        exptotal2 = "Rs. 400"

        if acttotal1 == exptotal1 and acttotal2 == exptotal2:
            self.logger.info("Step 10: Product total prices verified successfully")
        else:
            self.logger.error("Step 10: Product total price verification failed")
            CommonFunction.captureSS(driver, "AddProductsToCart")
            assert False

        self.logger.info("********** Add Products to Cart Test Completed Successfully **********")

