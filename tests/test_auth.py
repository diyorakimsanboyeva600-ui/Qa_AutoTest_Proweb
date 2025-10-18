import time
from time import sleep
from pages.auth_page import AuthPage
from pages.home_page import  import HomePage
def test_auth_chrome(driver_chrome):
    # driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    # auth_page = AuthPage(driver_chrome)
    # auth_page.enter_phone_number("998944492306")
    # time.sleep(1)
    # auth_page.click_btn_next()
    # auth_page.enter_password("Diyora2306")
    # time.sleep(1)
    # auth_page.click_btn_submit()
    # try:
    #     auth_page.click_btn_sessions()
    #     time.sleep(2)
    #     auth_page.click_btn_finish()
    except:
        pass


    home_page = HomePage(driver_chrome)
    home_page.click_profile_button()
    time.sleep(2)
    home_page.click_profile_button()


def test_invalidauth_chrome(driver_chrome):
    # driver_chrome.get("https://my.proweb.uz/log-in?q=/home")
    # auth_page = AuthPage(driver_chrome)
    # auth_page.enter_phone_number("998339255919")
    # time.sleep(1)
    # auth_page.click_btn_next()


