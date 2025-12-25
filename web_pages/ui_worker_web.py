from web_pages.main_page import MainPage
from web_pages.auth_user_page import AuthUserPage
from web_pages.recovery_password_page import PasswordRecoveryPage
from web_pages.user_profile_page import UserProfilePage
from web_pages.test_create_order_page import CreateOrderPage


class UIWorkerWeb(
    MainPage,
    AuthUserPage,
    PasswordRecoveryPage,
    UserProfilePage,
    CreateOrderPage
):
    def __init__(self, driver):
        super().__init__(driver)