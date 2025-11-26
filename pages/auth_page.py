from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException

class AuthPage:
    def __init__(self, driver):
        self.driver = driver
        self.close_window = (By.CSS_SELECTOR, '.t-popup_show > div:nth-child(1) > button:nth-child(1)')
        self.shevchenko_btn = (By.CSS_SELECTOR,'#sbs-810896283-1728847886157 > a:nth-child(1)')
        self.luxury_btn = (By.CSS_SELECTOR,'#sbs-810896283-1684091416263 > a:nth-child(1)')
        self.premium_btn = (By.CSS_SELECTOR, '#sbs-810896283-1666812174762 > a:nth-child(1)')
        self.classic_btn = (By.CSS_SELECTOR, '#sbs-810896283-1666812185697 > a:nth-child(1)')
        self.shevchenko_k1 = (By.CSS_SELECTOR, '.tn-elem__8096875201667321240437 > a:nth-child(1)')
        self.shevchenko_k2 = (By.CSS_SELECTOR, '.tn-elem__8096875221667321240437 > a:nth-child(1)')
        self.shevchenko_k3 = (By.CSS_SELECTOR, '.tn-elem__8096875241667321240437 > a:nth-child(1)')
        self.shevchenko_k4 = (By.CSS_SELECTOR, '.tn-elem__8096875261667321240437 > a:nth-child(1)')
        self.shevchenko_k6 = (By.CSS_SELECTOR, '.tn-elem__8096875301667321240437 > a:nth-child(1)')
        self.shevchenko_k7 = (By.CSS_SELECTOR, '.tn-elem__8096875321667321240437 > a:nth-child(1)')
        self.shevchenko_k8 = (By.CSS_SELECTOR, '.tn-elem__8101402521667321240437 > a:nth-child(1)')
        self.open_kalyan_menu = (By.CSS_SELECTOR, '#sbs-809687536-1683983101634 > a:nth-child(1)')
        self.open_bar_menu = (By.CSS_SELECTOR, '#sbs-809687540-1668623193436 > a:nth-child(1)')
        self.open_tea_menu = (By.CSS_SELECTOR, '#sbs-809687543-1666209242812 > a:nth-child(1)')
        self.game_list = (By.CSS_SELECTOR, '#sbs-1101517591-1668623193436 > a:nth-child(1)')
        self.game_list_right_page = (By.CSS_SELECTOR, 'button.t-slds__arrow-right')
        self.game_list_left_page = (By.CSS_SELECTOR, 'button.t-slds__arrow-left')
        self.faq_1q = (By.CSS_SELECTOR, 'div.t-item:nth-child(1) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_2q = (By.CSS_SELECTOR, 'div.t-item:nth-child(2) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_3q = (By.CSS_SELECTOR, 'div.t-item:nth-child(3) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_4q = (By.CSS_SELECTOR, 'div.t-item:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_5q = (By.CSS_SELECTOR, 'div.t-item:nth-child(5) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_6q = (By.CSS_SELECTOR, 'div.t-item:nth-child(6) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_7q = (By.CSS_SELECTOR, 'div.t-item:nth-child(7) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.faq_8q = (By.CSS_SELECTOR, 'div.t-item:nth-child(8) > div:nth-child(1) > div:nth-child(1) > div:nth-child(1) > button:nth-child(1)')
        self.for_bron_name = (By.CSS_SELECTOR, '#nm-1531306243545')
        self.for_bron_tel = (By.CSS_SELECTOR, '#ph-1531306540094')
        self.for_bron_time = (By.CSS_SELECTOR, '#tm-1666807178683')
        self.send_bron = (By.CSS_SELECTOR, '.tn-form__submit > button:nth-child(1)')
        self.open_snecs_menu = (By.CSS_SELECTOR, '#sbs-1089819291-1666209242812 > a:nth-child(1)')
        self.close_from = (By.CSS_SELECTOR, '.t-form-success-popup__close-icon')
        self.luxury_k1 = (By.CSS_SELECTOR, '.tn-elem__5904105221667321240437 > a:nth-child(1)')
        self.luxury_k2 = (By.CSS_SELECTOR, '.tn-elem__5904105241667321240437 > a:nth-child(1)')
        self.luxury_k3 = (By.CSS_SELECTOR, '.tn-elem__5904105261667321240437 > a:nth-child(1)')
        self.luxury_k4 = (By.CSS_SELECTOR, '.tn-elem__5904105281667321240437 > a:nth-child(1)')
        self.luxury_k5 = (By.CSS_SELECTOR, '.tn-elem__5904105301667321240437 > a:nth-child(1)')
        self.luxury_k6 = (By.CSS_SELECTOR, '.tn-elem__5904105321667321240437 > a:nth-child(1)')
        self.luxury_k7 = (By.CSS_SELECTOR, '.tn-elem__5904105341667321240437 > a:nth-child(1)')
        self.premium_k1 = (By.CSS_SELECTOR, '.tn-elem__5087909961667321240437 > a:nth-child(1)')
        self.premium_k2 = (By.CSS_SELECTOR, '.tn-elem__5151625671667321240437 > a:nth-child(1)')
        self.premium_k3 = (By.CSS_SELECTOR, '.tn-elem__5151633151667321240437 > a:nth-child(1)')
        self.premium_k4 = (By.CSS_SELECTOR, '.tn-elem__5151636141667321240437 > a:nth-child(1)')
        self.premium_k5 = (By.CSS_SELECTOR, '.tn-elem__5151637921667321240437 > a:nth-child(1)')
        self.premium_k6 = (By.CSS_SELECTOR, '.tn-elem__5151640751667321240437 > a:nth-child(1)')
        self.premium_k7 = (By.CSS_SELECTOR, '.tn-elem__5151642491667321240437 > a:nth-child(1)')
        self.premium_k8 = (By.CSS_SELECTOR, '.tn-elem__5151654851667321240437 > a:nth-child(1)')
        self.premium_k9 = (By.CSS_SELECTOR, '.tn-elem__5151652801667321240437 > a:nth-child(1)')
        self.classic_k0 = (By.CSS_SELECTOR, '#sbs-515167844-1667321240437 > a:nth-child(1)')
        self.classic_k1 = (By.CSS_SELECTOR, '#sbs-515169204-1667321240437 > a:nth-child(1)')
        self.classic_k2 = (By.CSS_SELECTOR, '#sbs-515168242-1667321240437 > a:nth-child(1)')
        self.classic_k3 = (By.CSS_SELECTOR, '#sbs-515169401-1667321240437 > a:nth-child(1)')
        self.classic_k4 = (By.CSS_SELECTOR, '#sbs-515169506-1667321240437 > a:nth-child(1)')
        self.classic_k5 = (By.CSS_SELECTOR, '#sbs-515170535-1667321240437 > a:nth-child(1)')
        self.classic_k6 = (By.CSS_SELECTOR, '#sbs-515169754-1667321240437 > a:nth-child(1)')
        self.classic_k7 = (By.CSS_SELECTOR, '#sbs-515170408-1667321240437 > a:nth-child(1)')
        self.classic_k8 = (By.CSS_SELECTOR, '#sbs-515170351-1667321240437 > a:nth-child(1)')
        self.classic_k9 = (By.CSS_SELECTOR, '#sbs-515171126-1667321240437 > a:nth-child(1)')




    def close_window_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.close_window)).click()

    def goto_shevchenko_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_btn)).click()

    def open_shevchenko_k1(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k1)).click()

    def open_shevchenko_k2(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k2)).click()

    def open_shevchenko_k3(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k3)).click()

    def open_shevchenko_k4(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k4)).click()

    def open_shevchenko_k6(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k6)).click()

    def open_shevchenko_k7(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k7)).click()

    def open_shevchenko_k8(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.shevchenko_k8)).click()

    def open_kalyan_menu_click(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.open_kalyan_menu)).click()

    def open_bar_menu_click(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.open_bar_menu)).click()

    def open_tea_menu_click(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.open_tea_menu)).click()

    def open_game_list(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.game_list)).click()

    def click_game_list_right_page(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.game_list_right_page)).click()

    def click_game_list_left_page(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.game_list_left_page)).click()

    def click_faq_1q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_1q)).click()

    def click_faq_2q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_2q)).click()

    def click_faq_3q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_3q)).click()

    def click_faq_4q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_4q)).click()

    def click_faq_5q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_5q)).click()

    def click_faq_6q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_6q)).click()

    def click_faq_7q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_7q)).click()

    def click_faq_8q(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.faq_8q)).click()

    def input_for_bron_name(self,for_bron_name):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.for_bron_name)).send_keys(for_bron_name)

    def input_for_bron_tel(self,for_bron_tel):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.for_bron_tel)).send_keys(for_bron_tel)

    def input_for_bron_time(self,for_bron_time):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.presence_of_element_located(self.for_bron_time)).send_keys(for_bron_time)

    def click_send_bron(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.send_bron)).click()

    def click_open_snecs_menu(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.open_snecs_menu)).click()


    def click_close_form(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.close_from)).click()


    def goto_premium_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_btn)).click()

    def goto_luxury_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_btn)).click()

    def goto_classic_btn(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_btn)).click()

    def open_luxury_k1(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k1)).click()

    def open_luxury_k2(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k2)).click()

    def open_luxury_k3(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k3)).click()

    def open_luxury_k4(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k4)).click()

    def open_luxury_k5(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k5)).click()

    def open_luxury_k6(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k6)).click()

    def open_luxury_k7(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.luxury_k7)).click()

    def open_premium_k1(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k1)).click()

    def open_premium_k2(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k2)).click()

    def open_premium_k3(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k3)).click()

    def open_premium_k4(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k4)).click()

    def open_premium_k5(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k5)).click()

    def open_premium_k6(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k6)).click()

    def open_premium_k7(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k7)).click()

    def open_premium_k8(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k8)).click()

    def open_premium_k9(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.premium_k9)).click()

    def open_classic_k0(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k0)).click()

    def open_classic_k1(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k1)).click()

    def open_classic_k2(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k2)).click()

    def open_classic_k3(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k3)).click()

    def open_classic_k4(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k4)).click()

    def open_classic_k5(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k5)).click()

    def open_classic_k6(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k6)).click()

    def open_classic_k7(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k7)).click()

    def open_classic_k8(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k8)).click()

    def open_classic_k9(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(self.classic_k9)).click()

