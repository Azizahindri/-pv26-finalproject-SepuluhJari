from PySide6.QtWidgets import QApplication

class UserController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

        # Callback yang akan diisi oleh main.py setelah login berhasil
        # agar typing_controller dan history_controller mendapat user_id
        self.on_login_success = None

        # Navigasi Login ↔ Register
        self.view.login_view.switch_to_register.connect(self.view.show_register)
        self.view.register_view.switch_to_login.connect(self.view.show_login)

        # Proses form login dan register
        self.view.login_view.login_requested.connect(self.handle_login)
        self.view.register_view.register_requested.connect(self.handle_register)

    def handle_login(self, username, password):
        if not username or not password:
            self.view.show_message("Error", "Username dan Password tidak boleh kosong!", is_error=True)
            return

        success, message = self.model.authenticate(username, password)
        if success:
            user_id = self.model.get_user_id(username)
            # Beritahu kontroler lain siapa yang baru login
            if self.on_login_success:
                self.on_login_success(user_id, username)
            self.view.login_view.clear_inputs()
            self.view.show_main_menu()
        else:
            self.view.show_message("Gagal", message, is_error=True)

    def handle_register(self, username, password, confirm_password):
        if not username or not password or not confirm_password:
            self.view.show_message("Error", "Semua kolom wajib diisi!", is_error=True)
            return

        if password != confirm_password:
            self.view.show_message("Error", "Password dan Konfirmasi tidak cocok!", is_error=True)
            return

        success, message = self.model.register(username, password)
        if success:
            self.view.show_message("Sukses", message)
            self.view.register_view.clear_inputs()
            self.view.show_login()
        else:
            self.view.show_message("Gagal", message, is_error=True)