from PySide6.QtWidgets import QWidget, QVBoxLayout, QStackedWidget, QMessageBox

from view.login import LoginView
from view.register import RegisterView
from view.main_menu import MainMenuView

class MainView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sepuluh Jari")
        self.resize(1080,  720)

        self.stacked_widget = QStackedWidget(self)
        
        self.login_view = LoginView()
        self.register_view = RegisterView()
        self.mainmenu_View = MainMenuView()

        self.stacked_widget.addWidget(self.login_view)
        self.stacked_widget.addWidget(self.register_view)
        self.stacked_widget.addWidget(self.mainmenu_View)

        layout = QVBoxLayout(self)
        layout.addWidget(self.stacked_widget)

    def show_login(self):
        self.stacked_widget.setCurrentWidget(self.login_view)

    def show_register(self):
        self.stacked_widget.setCurrentWidget(self.register_view)

    def show_message(self, title, message, is_error=False):
        if is_error:
            QMessageBox.warning(self, title, message)
        else:
            QMessageBox.information(self, title, message)
    
    def show_main_menu(self):  
        self.stacked_widget.setCurrentWidget(self.mainmenu_View)