import time
import pytest
from selenium import webdriver
from PageClasses.Home import HomePage
from PageClasses.Signup_LoginPage import SignupLoginPage
from Utility.utility import CommonFunction


class TestRegisterUser:
    logger = CommonFunction.loggen()

    def test_registeruser(self, setup):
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
        signloginobj.enterName("Bittu")

        self.logger.info("Entering user email")
        signloginobj.enterEmail("bittu1400@gmail.com")

        self.logger.info("Clicking on Signup button")
        signloginobj.clickSignUpBtn()

        self.logger.info("Verifying Enter Account Information headline")
        ActEAThealine = signloginobj.getEAI()
        expEATheadline = "ENTER ACCOUNT INFORMATION"
        if ActEAThealine == expEATheadline:
            assert True
        else:
            self.logger.info("Enter Account Information headline verification failed")
            CommonFunction.captureSS(driver, "TestRegisterUser")
            assert False

        self.logger.info("Selecting title")
        signloginobj.select_title("Mrs")

        self.logger.info("Entering password")
        signloginobj.enterPwd("Bittu@1234")

        self.logger.info("Selecting date of birth")
        signloginobj.select_date_of_birth(
            "23",
            "May",
            "1970"
        )

        self.logger.info("Clicking Newsletter checkbox")
        signloginobj.clickNewsletter()

        self.logger.info("Clicking Receive Special Offers checkbox")
        signloginobj.clickRSO()

        self.logger.info("Entering first name")
        signloginobj.enterFirstName("Bittu")

        self.logger.info("Entering last name")
        signloginobj.enterLastName("Kale")

        self.logger.info("Entering company name")
        signloginobj.enterCompany("Santra Company")

        self.logger.info("Entering address")
        signloginobj.enterAddress("Katpur")

        self.logger.info("Entering second address")
        signloginobj.enterAddress2("At Post Katpur,Morshi,Amravati")

        self.logger.info("Selecting country")
        signloginobj.select_country("India")

        self.logger.info("Entering state")
        signloginobj.enterState("Maharashtra")

        self.logger.info("Entering city")
        signloginobj.enterCity("Amravati")

        self.logger.info("Entering zipcode")
        signloginobj.enterZipcode("444709")

        self.logger.info("Entering mobile number")
        signloginobj.enterMnumber("1234567876")

        self.logger.info("Clicking on Create Account button")
        signloginobj.clickCreateAccountBtn()

        self.logger.info("Verifying Account Created message")
        ActAccreatedtext = signloginobj.getAccountCreatedtext()
        expAccreatedtext = "ACCOUNT CREATED!"
        if ActAccreatedtext == expAccreatedtext:
            assert True
        else:
            self.logger.info("Account Created message verification failed")
            CommonFunction.captureSS(driver, "TestRegisterUser")
            assert False

        self.logger.info("Clicking Continue button")
        signloginobj.clickContinueBtn()

        self.logger.info("Verifying user is logged in")
        assert signloginobj.verify_logged_in("Bittu")

        self.logger.info("Clicking on Delete Account button")
        signloginobj.click_delete_account()

        self.logger.info("Verifying Account Deleted message")
        actaccdelectedtext = signloginobj.getaccountdelectedtext()
        expaccdelectedtext = "ACCOUNT DELETED!"
        if actaccdelectedtext == expaccdelectedtext:
            assert True
        else:
            self.logger.info("Account Deleted message verification failed")
            CommonFunction.captureSS(driver, "TestRegisterUser")
            assert False

        self.logger.info("Clicking on Continue button after account deletion")
        signloginobj.clickonContinueBtn()

        self.logger.info("********** Test Register User Completed **********")