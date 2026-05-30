import sys
from PySide6.QtWidgets import QApplication
from database.userModel import UserModel
from view.main import MainView
from controller.userController import UserController
from controller.mainmenuController import MainMenuController

if __name__ == "__main__":

    #ini stling global qss
    app = QApplication(sys.argv)
    try:
        with open("style.qss", "r") as style_file:
            app.setStyleSheet(style_file.read())
    except FileNotFoundError:
        print("Peringatan: File style.qss tidak ditemukan.")

    db_model = UserModel()
    main_window = MainView()

    # Inisialisasi untuk kontroler
    user_controller = UserController(model=db_model, view=main_window)
    main_menu_controller = MainMenuController(view=main_window) 

    main_window.show()
    sys.exit(app.exec())