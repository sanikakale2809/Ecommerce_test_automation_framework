import time
from PageClasses.Home import HomePage
from PageClasses.Signup_LoginPage import SignupLoginPage
from Utility.utility import CommonFunction

class TestLoginUser:
    logger = CommonFunction.loggen()


    def test_LoginUserwithcorrectemailandpassword(self,setup):
        self.logger.info("*********** Test Login User Start With Correct Email And Password ***********")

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
        signloginobj.enteremailAdd("sanikakale1000@gmail.com")

        self.logger.info("Enter Password ")
        signloginobj.enterPassword("sanika1234")

        self.logger.info("Clicking Login button")
        signloginobj.clickLgnBtn()

        self.logger.info("Verifying user is logged in")
        assert signloginobj.verify_logged_in("sanika")

        self.logger.info("Clicking on Delete Account button")
        signloginobj.click_delete_account()

        self.logger.info("Verifying Account Deleted message")
        actaccdelectedtext = signloginobj.getaccountdelectedtext()
        expaccdelectedtext = "ACCOUNT DELETED!"
        if actaccdelectedtext == expaccdelectedtext:
            assert True
        else:
            self.logger.info("Account Deleted message verification failed")
            CommonFunction.captureSS(driver, "TestLoginUser")
            assert False

        driver.close()

        self.logger.info("********** Test Login User with correct email and password Completed **********")

    def test_LoginUserwithinvalidemailandpassword(self, setup):
        self.logger.info("*********** Test Login User With invalid  Email And Password start ***********")

        driver = setup
        homeobj = HomePage(driver)

        self.logger.info("Clicking on Signup/Login button")
        homeobj.clickSignUpLgnBtn()
        time.sleep(2)

        signloginobj = SignupLoginPage(driver)

        self.logger.info("Verifying Login to your account headline")
        actheadline1 = signloginobj.getheadline1()
        expheadline1 = "Login to your account"
        if actheadline1 == expheadline1:
            assert True
        else:
            self.logger.info("Verifying Login to your account headline")
            CommonFunction.captureSS(driver, "TestLoginUser")
            assert False

        self.logger.info("Enter Email Address")
        signloginobj.enteremailAdd("sanikakale@gmail.com")

        self.logger.info("Enter Password ")
        signloginobj.enterPassword("bittu")

        self.logger.info("Clicking Login button")
        signloginobj.clickLgnBtn()

        actloginerror=signloginobj.getloginerror()
        exploginerror="Your email or password is incorrect!"
        if actloginerror==exploginerror:
            assert True
        else:
            self.logger.info("Verify login error msg is Correct")
            CommonFunction.captureSS(driver, "TestLoginUser")
            assert False

        self.logger.info("********** Test Login User with invalid email and password Completed **********")