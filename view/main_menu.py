from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, Signal

class MainMenuView(QWidget):
    play_requested = Signal()
    leaderboard_requested = Signal()
    logout_requested = Signal()
    theme_toggle_requested = Signal()

    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)

        # Tombol tema pojok kanan atas
        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(20, 14, 20, 0)
        top_bar.addStretch()
        self.theme_btn = QPushButton("🌙 / ☀️")
        self.theme_btn.setObjectName("backBtn")
        self.theme_btn.setFixedWidth(80)
        self.theme_btn.setToolTip("Ganti Mode Gelap / Terang")
        self.theme_btn.clicked.connect(self.theme_toggle_requested.emit)
        top_bar.addWidget(self.theme_btn)
        outer.addLayout(top_bar)

        # Konten tengah
        center = QVBoxLayout()
        center.setAlignment(Qt.AlignCenter)
        center.setSpacing(14)

        title = QLabel("SepuluhJari")
        title.setObjectName("pageTitle")
        title.setStyleSheet("font-size: 36px; font-weight: bold; letter-spacing: 2px;")
        title.setAlignment(Qt.AlignCenter)
        center.addWidget(title)

        sub = QLabel("Latihan mengetik 10 jari")
        sub.setObjectName("authorLabel")
        sub.setAlignment(Qt.AlignCenter)
        center.addWidget(sub)
        center.addSpacing(30)

        for text, obj_name, signal in [
            ("Main", "accentBtn", self.play_requested),
            ("Leaderboard", "", self.leaderboard_requested),
            ("Keluar", "deleteBtn", self.logout_requested),
        ]:
            btn = QPushButton(text)
            btn.setMinimumHeight(44)
            btn.setFixedWidth(300)
            if obj_name:
                btn.setObjectName(obj_name)
            btn.clicked.connect(signal.emit)
            center.addWidget(btn, alignment=Qt.AlignCenter)

        outer.addStretch()
        outer.addLayout(center)
        outer.addStretch()