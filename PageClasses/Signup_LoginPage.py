from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class SignupLoginPage:

    __headline="//h2[text()='New User Signup!']"
    __headline1="//h2[text()='Login to your account']"
    __emailAdd="(//input[@placeholder='Email Address'])[1]"
    __LgnPwd="//input[@placeholder='Password']"
    __LgnBtn="//button[text()='Login']"
    __loginerror="//p[text()='Your email or password is incorrect!']"
    __NM="//input[@placeholder='Name']"
    __Email="(//input[@placeholder='Email Address'])[2]"
    __errorEmail="//p[text()='Email Address already exist!']"
    __SgnBtn="//button[text()='Signup']"
    __EAI="//b[text()='Enter Account Information']"
    __TMr="(//div[@class='radio'])[1]"
    __TMrs="(//div[@class='radio'])[2]"
    __PWD="//input[@id='password']"
    __day_dropdown="//select[@id='days']"
    __month_dropdown="//select[@id='months']"
    __year_dropdown="//select[@id='years']"
    __CheckNewsletter="//input[@id='newsletter']"
    __CheckRSO="//input[@id='optin']"
    __FName="//input[@id='first_name']"
    __LName="//input[@id='last_name']"
    __Company="//input[@id='company']"
    __Address="//input[@id='address1']"
    __ADS="//input[@id='address2']"
    __Country="//select[@id='country']"
    __state="//input[@id='state']"
    __City="//input[@id='city']"
    __Zipcode="//input[@id='zipcode']"
    __Mnumber="//input[@id='mobile_number']"
    __CABtn="//button[text()='Create Account']"
    __AccCreHeadlin="//b[text()='Account Created!']"
    __Ctn="//a[text()='Continue']"
    __loggedinas="//a[contains(text(),'Logged in as')]"
    __deleteaccountbtn="//i[@class='fa fa-trash-o']"
    __AccDelHeadline="//b[text()='Account Deleted!']"
    __CtnBtn="//a[text()='Continue']"


    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def getheadline(self):
        actheadline=self.driver.find_element(By.XPATH,self.__headline).text
        return actheadline

    def getheadline1(self):
        actheadline1=self.driver.find_element(By.XPATH,self.__headline1).text
        return actheadline1

    def enteremailAdd(self,eValue):
        self.driver.find_element(By.XPATH,self.__emailAdd).send_keys(eValue)

    def enterPassword(self,pWValue):
        self.driver.find_element(By.XPATH,self.__LgnPwd).send_keys(pWValue)

    def clickLgnBtn(self):
        self.driver.find_element(By.XPATH,self.__LgnBtn).click()

    def getloginerror(self):
        actloginerrortext=self.driver.find_element(By.XPATH,self.__loginerror).text
        return actloginerrortext

    def enterName(self,nmValue):
        self.driver.find_element(By.XPATH,self.__NM).send_keys(nmValue)

    def enterEmail(self,emailValue):
        self.driver.find_element(By.XPATH,self.__Email).send_keys(emailValue)

    def clickSignUpBtn(self):
        self.driver.find_element(By.XPATH,self.__SgnBtn).click()

    def geterrorMsg(self):
        actemailerrormsg=self.driver.find_element(By.XPATH,self.__errorEmail).text
        return actemailerrormsg

    def getEAI(self):
        acttext=self.driver.find_element(By.XPATH,self.__EAI).text
        return acttext

    def select_title(self, title):

        if title.lower() == "Mr":
            self.driver.find_element(By.XPATH,self.__TMr).click()

        elif title.lower() == "Mrs":
            self.driver.find_element(By.XPATH,self.__TMrs).click()

    def enterPwd(self,pwValue):
        self.driver.find_element(By.XPATH,self.__PWD).send_keys(pwValue)

    def select_date_of_birth(self, day, month, year):
        Select(self.driver.find_element(By.XPATH, self.__day_dropdown)).select_by_value(day)

        Select(self.driver.find_element(By.XPATH, self.__month_dropdown)).select_by_visible_text(month)

        Select(self.driver.find_element(By.XPATH, self.__year_dropdown)).select_by_value(year)

    def clickNewsletter(self):
        newsletter = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__CheckNewsletter))
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", newsletter
        )

        self.wait.until(
            lambda driver: newsletter.is_displayed() and newsletter.is_enabled()
        )

        self.driver.execute_script("arguments[0].click();", newsletter)

    def clickRSO(self):
        rso = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__CheckRSO))
        )

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", rso
        )

        self.driver.execute_script("arguments[0].click();", rso)

    def enterFirstName(self,firstNameValue):
        self.driver.find_element(By.XPATH,self.__FName).send_keys(firstNameValue)

    def enterLastName(self,lastNameValue):
        self.driver.find_element(By.XPATH,self.__LName).send_keys(lastNameValue)

    def enterCompany(self,companyValue):
        self.driver.find_element(By.XPATH,self.__Company).send_keys(companyValue)

    def enterAddress(self,addressValue):
        self.driver.find_element(By.XPATH,self.__Address).send_keys(addressValue)

    def enterAddress2(self,addValue):
        self.driver.find_element(By.XPATH,self.__Address).send_keys(addValue)

    def select_country(self, country_name):
        country_dropdown = self.driver.find_element(By.XPATH,self.__Country)
        Select(country_dropdown).select_by_visible_text(country_name)

    def enterState(self,state):
        self.driver.find_element(By.XPATH,self.__state).send_keys(state)

    def enterCity(self,city):
        self.driver.find_element(By.XPATH,self.__City).send_keys(city)

    def enterZipcode(self,zipcode):
        self.driver.find_element(By.XPATH,self.__Zipcode).send_keys(zipcode)

    def enterMnumber(self,mobile_number):
        self.driver.find_element(By.XPATH,self.__Mnumber).send_keys(mobile_number)

    def clickCreateAccountBtn(self):
        self.driver.find_element(By.XPATH,self.__CABtn).click()

    def getAccountCreatedtext(self):
        actText=self.driver.find_element(By.XPATH,self.__AccCreHeadlin).text
        return actText

    def clickContinueBtn(self):
        self.driver.find_element(By.XPATH,self.__Ctn).click()

    def verify_logged_in(self, username):
        logged_in_element = self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__loggedinas))
        )
        return username in logged_in_element.text

    def click_delete_account(self):
        self.wait.until(
            EC.element_to_be_clickable((By.XPATH, self.__deleteaccountbtn))
        ).click()

    def getaccountdelectedtext(self):
        actaccountdelectedtext=self.driver.find_element(By.XPATH,self.__AccDelHeadline).text
        return actaccountdelectedtext

    def clickonContinueBtn(self):
        self.driver.find_element(By.XPATH,self.__CtnBtn).click()




