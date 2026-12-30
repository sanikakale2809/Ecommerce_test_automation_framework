
from PageClasses.Home import HomePage
from PageClasses.TestCases import TestCasesPage
from Utility.utility import CommonFunction


class TestTestCases:
    logger = CommonFunction.loggen()

    def test_TestCases(self, setup):

        driver = setup
        self.logger.info("********** Test Cases Test Started **********")

        # # Verify Home Page
        homeobj = HomePage(driver)
        # actTitle = homeobj.getTitle()
        # exptitle = "Automation"
        #
        # if actTitle == exptitle:
        #     assert True
        #     self.logger.info("Home Page verified successfully")
        # else:
        #     self.logger.error("Home Page verification failed")
        #     CommonFunction.captureSS(driver, "TestCases")
        #     assert False

        # Click Test Cases Button
        homeobj.clckTestCases()
        self.logger.info("Clicked on Test Cases button")

        # Verify Test Cases Page
        testcasesobj = TestCasesPage(driver)
        acttext = testcasesobj.getText()
        exptext = "TEST CASES"

        if acttext == exptext:
            assert True
            self.logger.info("Test Cases page verified successfully")
        else:
            self.logger.error("Test Cases page verification failed")
            CommonFunction.captureSS(driver, "TestCases")
            assert False

        self.logger.info("********** Test Cases Test Completed Successfully **********")
