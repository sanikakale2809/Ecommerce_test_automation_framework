import time
from PageClasses.Home import HomePage
from PageClasses.Signup_LoginPage import SignupLoginPage
from Utility.utility import CommonFunction

class TestLogOutUser:
    logger = CommonFunction.loggen()

    def test_LogoutUser(self,setup):
        self.logger.info("******* Test Logout User start********")

        driver = setup
        homeobj = HomePage(driver)

        self.logger.info("Clicking on Signup/Login button")
        homeobj.clickSignUpLgnBtn()
        time.sleep(2)

        signloginobj = SignupLoginPage(driver)

        self.logger.info("Verifying Login to your account headline")
        actheadline1= signloginobj.getheadline1()
        expheadline1="Login to your account"
        if actheadline1==expheadline1:
            assert True
        else:
            self.logger.info("Verifying Login to your account headline")
            CommonFunction.captureSS(driver,"TestLoginUser")
            assert False


        self.logger.info("Enter Email Address")
        signloginobj.enteremailAdd("om1000@gmail.com")

        self.logger.info("Enter Password ")
        signloginobj.enterPassword("om1234")

        self.logger.info("Clicking Login button")
        signloginobj.clickLgnBtn()

        self.logger.info("Verifying user is logged in")
        assert signloginobj.verify_logged_in("Om")

        homeobj.clicklogout()
        time.sleep(2)