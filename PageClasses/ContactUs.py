from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ContactUsPage:

    __GetInTouch = "//h2[text()='Get In Touch']"
    __Name = "//input[@name='name']"
    __Email = "//input[@name='email']"
    __Subject = "//input[@name='subject']"
    __Message = "//textarea[@name='message']"
    __UploadFile = "//input[@name='upload_file']"
    __Submit = "//input[@name='submit']"
    __SuccessMsg = "(//div[text()='Success! Your details have been submitted successfully.'])[1]"
    __HomeBtn = "/html/body/div[1]/div[2]/div[1]/div/div[3]/a/span"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def getGetInTouchText(self):
        return self.driver.find_element(By.XPATH, self.__GetInTouch).text

    def enterName(self, name):
        self.driver.find_element(By.XPATH, self.__Name).send_keys(name)

    def enterEmail(self, email):
        self.driver.find_element(By.XPATH, self.__Email).send_keys(email)

    def enterSubject(self, subject):
        self.driver.find_element(By.XPATH, self.__Subject).send_keys(subject)

    def enterMessage(self, message):
        self.driver.find_element(By.XPATH, self.__Message).send_keys(message)

    def uploadFile(self, file_path):
        self.driver.find_element(By.XPATH, self.__UploadFile).send_keys(file_path)

    def clickSubmit(self):
        self.driver.find_element(By.XPATH, self.__Submit).click()

    def acceptAlert(self):
        self.wait.until(EC.alert_is_present())
        self.driver.switch_to.alert.accept()

    def getSuccessMessage(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.XPATH, self.__SuccessMsg))
        ).text

    def clickHome(self):
        self.driver.find_element(By.XPATH, self.__HomeBtn).click()