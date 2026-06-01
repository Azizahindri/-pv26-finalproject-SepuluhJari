import sys
from PySide6.QtWidgets import QApplication

from database.userModel import UserModel
from database.typingModel import TypingModel
from view.main import MainView
from controller.userController import UserController
from controller.mainmenuController import MainMenuController
from controller.typing_controller import TypingController
from controller.history_controller import HistoryController

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Load tema gelap sebagai default
    try:
        with open("style_dark.qss", "r") as f:
            app.setStyleSheet(f.read())
    except FileNotFoundError:
        # Fallback ke style.qss lama jika ada
        try:
            with open("style.qss", "r") as f:
                app.setStyleSheet(f.read())
        except FileNotFoundError:
            print("Peringatan: File style tidak ditemukan.")

    db_model = UserModel()
    typing_model = TypingModel()
    main_window = MainView()

    # Inisialisasi kontroler dengan user_id=None dulu, akan diupdate setelah login
    typing_ctrl = TypingController(
        view=main_window,
        typing_view=main_window.typing_view,
        model=typing_model,
        user_id=None,
        username=None,
    )
    history_ctrl = HistoryController(
        view=main_window,
        history_view=main_window.history_view,
        model=typing_model,
        user_id=None,
        username=None,
    )

    user_controller = UserController(model=db_model, view=main_window)

    # Callback: setelah login berhasil, update user_id di semua kontroler
    def on_login_success(user_id, username):
        typing_ctrl.user_id = user_id
        typing_ctrl.username = username
        history_ctrl.user_id = user_id
        history_ctrl.username = username

    user_controller.on_login_success = on_login_success

    main_menu_controller = MainMenuController(
        view=main_window,
        typing_controller=typing_ctrl,
        history_controller=history_ctrl,
    )

    main_window.show()
    sys.exit(app.exec())