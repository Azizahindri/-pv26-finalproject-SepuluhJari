from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, Signal

class MainMenuView(QWidget):
    play_requested = Signal()
    leaderboard_requested = Signal()
    logout_requested = Signal()

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("Menu Utama")
        title.setStyleSheet("font-size: 26px; font-weight: bold; margin-bottom: 30px;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Tombol Main
        play_btn = QPushButton("Main")
        play_btn.setMinimumHeight(40)
        play_btn.setFixedWidth(300)
        play_btn.setStyleSheet("background-color: #e2b714; color: #323437; padding: 10px; font-weight: bold; border-radius: 8px;")
        play_btn.clicked.connect(self.play_requested.emit)
        layout.addWidget(play_btn)

        # Tombol Leaderboard
        leaderboard_btn = QPushButton("Leaderboard")
        leaderboard_btn.setMinimumHeight(40)
        leaderboard_btn.setFixedWidth(300)
        leaderboard_btn.setStyleSheet("background-color: transparent; color: #646669; border: 2px solid #646669; padding: 10px; font-weight: bold; border-radius: 8px;")
        leaderboard_btn.clicked.connect(self.leaderboard_requested.emit)
        layout.addWidget(leaderboard_btn)

        # Tombol Keluar 
        exit_btn = QPushButton("Keluar")
        exit_btn.setMinimumHeight(40)
        exit_btn.setFixedWidth(300)
        exit_btn.setStyleSheet("background-color: transparent; color: #ca4754; border: 2px solid #ca4754; padding: 10px; font-weight: bold; border-radius: 8px;")
        exit_btn.clicked.connect(self.logout_requested.emit)
        layout.addWidget(exit_btn)