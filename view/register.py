from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt, Signal

class RegisterView(QWidget):
    register_requested = Signal(str, str, str, str)  
    switch_to_login = Signal()

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        #layout utama
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(15) 

        title = QLabel("Halaman Register")
        title.setStyleSheet("font-size: 24px; font-weight: bold; margin-bottom: 20px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        self.full_name_input = QLineEdit()
        self.full_name_input.setPlaceholderText("Nama Lengkap")
        self.full_name_input.setFixedWidth(300)
        layout.addWidget(self.full_name_input)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setFixedWidth(300)
        layout.addWidget(self.username_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setFixedWidth(300)
        layout.addWidget(self.password_input)

        self.confirm_input = QLineEdit()
        self.confirm_input.setPlaceholderText("Konfirmasi Password")
        self.confirm_input.setEchoMode(QLineEdit.Password)
        self.confirm_input.setFixedWidth(300)
        layout.addWidget(self.confirm_input)
    
        register_btn = QPushButton("Daftar Akun")
        register_btn.setStyleSheet("background-color: #e2b714; color: #323437; padding: 8px; font-weight: bold; border-radius: 6px;")
        register_btn.clicked.connect(self._on_register_clicked)
        register_btn.setFixedWidth(300)
        layout.addWidget(register_btn)

        login_btn = QPushButton("Sudah punya akun? Login")
        login_btn.setFlat(True)
        login_btn.setStyleSheet("background-color: transparent; color: #646669; border: 2px solid #646669; padding: 8px; font-weight: bold; border-radius: 6px;")
        login_btn.clicked.connect(self.switch_to_login.emit)
        layout.addWidget(login_btn)

    def _on_register_clicked(self):
        self.register_requested.emit(
            self.full_name_input.text(),
            self.username_input.text(), 
            self.password_input.text(), 
            self.confirm_input.text()
        )

    def clear_inputs(self):
        self.full_name_input.clear()
        self.username_input.clear()
        self.password_input.clear()
        self.confirm_input.clear()