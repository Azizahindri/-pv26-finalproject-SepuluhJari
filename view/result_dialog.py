from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class ResultDialog(QDialog):
    def __init__(self, wpm, accuracy, duration, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Hasil Latihan")
        self.setModal(True)
        self.setFixedSize(400, 300)
        self.setup_ui(wpm, accuracy, duration)

    def setup_ui(self, wpm, accuracy, duration):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(16)

        # Judul
        title = QLabel("🎉  Latihan Selesai!")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("dialogTitle")
        title.setFont(QFont("Consolas", 16, QFont.Bold))
        layout.addWidget(title)

        # Frame statistik hasil
        result_frame = QFrame()
        result_frame.setObjectName("resultFrame")
        stats_layout = QHBoxLayout(result_frame)

        m, s = divmod(duration, 60)
        for label_text, value in [
            ("⌨ WPM", f"{wpm:.1f}"),
            ("✓ Akurasi", f"{accuracy:.1f}%"),
            ("⏱ Waktu", f"{m:02d}:{s:02d}"),
        ]:
            col = QVBoxLayout()
            val_lbl = QLabel(value)
            val_lbl.setAlignment(Qt.AlignCenter)
            val_lbl.setObjectName("resultValue")
            val_lbl.setFont(QFont("Consolas", 18, QFont.Bold))
            name_lbl = QLabel(label_text)
            name_lbl.setAlignment(Qt.AlignCenter)
            name_lbl.setObjectName("resultLabel")
            col.addWidget(val_lbl)
            col.addWidget(name_lbl)
            stats_layout.addLayout(col)
        layout.addWidget(result_frame)

        # Pesan motivasi berdasarkan WPM
        if wpm >= 60:
            msg = "Luar biasa! Kamu mengetik sangat cepat! 🔥"
        elif wpm >= 40:
            msg = "Bagus sekali! Terus berlatih! 💪"
        else:
            msg = "Semangat! Praktik membuahkan hasil! 🌱"

        msg_lbl = QLabel(msg)
        msg_lbl.setAlignment(Qt.AlignCenter)
        msg_lbl.setWordWrap(True)
        msg_lbl.setObjectName("motivMsg")
        layout.addWidget(msg_lbl)

        # Tombol: Main Lagi atau Menu Utama
        btn_row = QHBoxLayout()
        again_btn = QPushButton("🔄  Main Lagi")
        again_btn.setObjectName("accentBtn")
        again_btn.clicked.connect(self.accept)
        menu_btn = QPushButton("🏠  Menu Utama")
        menu_btn.setObjectName("backBtn")
        menu_btn.clicked.connect(self.reject)
        btn_row.addWidget(again_btn)
        btn_row.addWidget(menu_btn)
        layout.addLayout(btn_row)