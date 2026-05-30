from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt, Signal

class LoginView(QWidget):
    login_requested = Signal(str, str) 
    switch_to_register = Signal()

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15) 

        # --- Judul ---
        title = QLabel("Halaman Login")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # --- Input Username ---
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setFixedWidth(300)
        layout.addWidget(self.username_input)

        # --- Input Password ---
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedWidth(300)
        layout.addWidget(self.password_input)

        # --- Tombol Login ---
        login_btn = QPushButton("Login")
        login_btn.setFixedWidth(300)
        login_btn.setStyleSheet("background-color: #e2b714; color: #323437; padding: 8px; font-weight: bold; border-radius: 6px;")
        login_btn.clicked.connect(self._on_login_clicked)
        layout.addWidget(login_btn)

        # --- Tombol Register ---
        register_btn = QPushButton("Belum punya akun? Register")
        register_btn.setFixedWidth(300)
        register_btn.setFlat(True)
        register_btn.setStyleSheet("background-color: transparent; color: #646669; border: 2px solid #646669; padding: 8px; font-weight: bold; border-radius: 6px;")
        register_btn.clicked.connect(self.switch_to_register.emit)
        layout.addWidget(register_btn)

    def _on_login_clicked(self):
        self.login_requested.emit(self.username_input.text(), self.password_input.text())

    def clear_inputs(self):
        self.username_input.clear()
        self.password_input.clear()