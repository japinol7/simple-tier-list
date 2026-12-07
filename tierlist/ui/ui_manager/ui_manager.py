"""Module ui_manager."""
__author__ = 'Joan A. Pinol  (japinol)'

from tierlist.ui.ui_in_app.ui_in_app import UIInApp
from tierlist.ui.ui_main_menu.ui_main_menu import UIMainMenu


class UIManager:
    def __init__(self, app):
        self.name = "UI Manager"
        self.ui_in_app = UIInApp(app)
        self.ui_main_menu = UIMainMenu(app)

    def clean_app_data(self):
        self.ui_in_app.clean_app_data()
        self.ui_main_menu.clean_app_data()

    def set_app_data(self, app):
        self.ui_in_app.set_app_data(app)
        self.ui_main_menu.set_app_data(app)
