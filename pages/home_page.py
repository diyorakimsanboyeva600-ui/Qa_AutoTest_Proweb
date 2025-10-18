from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

class HomePage:
    def __init__ (self, driver):
         self. driver = driver
         self. profile_button = (By.CC_SELECTOR,"#app > div > div.header > div > div.header__avatar > div"
         self. exis_button = (By.CC_SELECTOR, "#app > div > div.inforation > div > divself.
         self. confirm_exist = (By.CC_SELECTOR,"#app > div > div.inforation > div > div"


    def click_exict_button(self):
        wait = WebdriveWait (self.drive, :10)


