import time
from PageClasses.Home import HomePage
from PageClasses.Signup_LoginPage import SignupLoginPage
from Utility.utility import CommonFunction


class TestRegisterUser:
    logger = CommonFunction.loggen()

    def test_registeruserwithexistEmail(self, setup):
        self.logger.info("********** Test Register User Started **********")

        driver = setup
        homeobj = HomePage(driver)

        self.logger.info("Clicking on Signup/Login button")
        homeobj.clickSignUpLgnBtn()
        time.sleep(2)

        signloginobj = SignupLoginPage(driver)

        self.logger.info("Verifying New User Signup headline")
        actheadline = signloginobj.getheadline()
        expheadline = "New User Signup!"
        if actheadline == expheadline:
            assert True
        else:
            self.logger.info("New User Signup headline verification failed")
            CommonFunction.captureSS(driver, "TestRegisterUser")
            assert False

        self.logger.info("Entering user name")
        signloginobj.enterName("sanika")

        self.logger.info("Entering existing user email")
        signloginobj.enterEmail("sanikakale1000@gmail.com")

        self.logger.info("Clicking on Signup button")
        signloginobj.clickSignUpBtn()

        acterroremailmsg=signloginobj.geterrorMsg()
        expmailerrormsg = "Email Address already exist!"
        if acterroremailmsg == expmailerrormsg:
            assert True
        else:
            self.logger.info("Email Address verification failed")
            CommonFunction.captureSS(driver, "TestRegisterUser")
            assert False
