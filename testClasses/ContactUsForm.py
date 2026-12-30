
from PageClasses.ContactUs import ContactUsPage
from Utility.utility import CommonFunction
from PageClasses.Home import HomePage


class TestContactUs:
    logger = CommonFunction.loggen()

    def test_ContactUs(self, setup):

        driver = setup
        self.logger.info("********** Test Contact Us Started **********")

        # Click Contact Us
        homeobj = HomePage(driver)
        homeobj.clickContact()
        self.logger.info("Clicked on Contact Us button")

        # Verify GET IN TOUCH
        contactobj = ContactUsPage(driver)
        acttext = contactobj.getGetInTouchText()
        expectedtext = "GET IN TOUCH"

        if acttext == expectedtext:
            assert True
            self.logger.info("GET IN TOUCH heading verified successfully")
        else:
            self.logger.error("GET IN TOUCH heading verification failed")
            CommonFunction.captureSS(driver, "TestContactUs")
            assert False

        # Enter Name
        contactobj.enterName("Sanika")
        self.logger.info("Entered Name")

        # Enter Email
        contactobj.enterEmail("sanika@gmail.com")
        self.logger.info("Entered Email")

        # Enter Subject
        contactobj.enterSubject("Testing Contact Us Form")
        self.logger.info("Entered Subject")

        # Enter Message
        contactobj.enterMessage("This is a test message for Contact Us form.")
        self.logger.info("Entered Message")

        # Upload File
        contactobj.uploadFile(
            r"C:\Users\Bhavesh\Sanika\PycharmProjects\Ecommerce_test_automation_framework\TestData\sample.txt"
        )
        self.logger.info("Uploaded File Successfully")

        # Submit Form
        contactobj.clickSubmit()
        self.logger.info("Clicked on Submit button")

        # Accept Alert
        contactobj.acceptAlert()
        self.logger.info("Accepted Confirmation Alert")

        # Verify Success Message
        actsuccessMessage = contactobj.getSuccessMessage()
        expsuccessMessage = "Success! Your details have been submitted successfully."

        if actsuccessMessage == expsuccessMessage:
            assert True
            self.logger.info("Success message verified successfully")
        else:
            self.logger.error("Success message verification failed")
            CommonFunction.captureSS(driver, "TestContactUs")
            assert False

        # Click Home
        contactobj.clickHome()
        self.logger.info("Clicked on Home button")

        # Verify Home Page
        if "Automation Exercise" in driver.title:
            assert True
            self.logger.info("Home page verified successfully")
        else:
            self.logger.error("Home page verification failed")
            CommonFunction.captureSS(driver, "TestContactUs")
            assert False

        self.logger.info("********** Test Contact Us Completed Successfully **********")

