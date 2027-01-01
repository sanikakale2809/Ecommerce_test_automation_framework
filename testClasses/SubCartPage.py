from PageClasses.Cart import CartPage
from PageClasses.Home import HomePage
from Utility.utility import CommonFunction
import time


class TestSubscription:
    logger = CommonFunction.loggen()

    def test_subscribeHomePage(self, setup):
        driver = setup
        self.logger.info("********** Verify Subscription in Cart Page Test Started **********")

        # Step 1, 2 and 3: Launch browser, navigate URL and verify Home Page
        homeobj = HomePage(driver)

        if "Automation Exercise" in driver.title:
            assert True
            self.logger.info("Home Page displayed successfully")
        else:
            self.logger.error("Home Page verification failed")
            CommonFunction.captureSS(driver, "VerifySubscription")
            assert False

        # Step 4: Scroll down to footer
        cartobj = CartPage(driver)
        cartobj.scrolltoFooter()
        self.logger.info("Scrolled to footer successfully")

        # Step 5: Verify SUBSCRIPTION text
        actsubtext = cartobj.getsubtext()
        expsubtext = "SUBSCRIPTION"

        if actsubtext == expsubtext:
            assert True
            self.logger.info("SUBSCRIPTION text verified successfully")
        else:
            self.logger.error("SUBSCRIPTION text verification failed")
            CommonFunction.captureSS(driver, "VerifySubscription")
            assert False

        # Step 6: Enter email address
        cartobj.enterEmailAdd("sanikakale1000@gmail.com")
        self.logger.info("Entered email address in subscription field")
        time.sleep(5)

        # Step 7: Click arrow button
        cartobj.clickarrow()
        self.logger.info("Clicked on subscription arrow button")

        # Step 8: Verify success message
        actsuccessmsg =cartobj.getsuccessmsg()
        expsuccessmsg = "You have been successfully subscribed!"

        self.logger.info("Actual subscription message: " + actsuccessmsg)

        if actsuccessmsg == expsuccessmsg:
            assert True
            self.logger.info("Subscription success message verified successfully")
        else:
            self.logger.error("Subscription success message verification failed")
            CommonFunction.captureSS(driver, "VerifySubscription")
            assert False

        self.logger.info("********** Verify Subscription in Cart Page Test Completed Successfully **********")
