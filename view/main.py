from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QStackedWidget, QMessageBox, QStatusBar
)
from PySide6.QtGui import QAction

from view.login import LoginView
from view.register import RegisterView
from view.main_menu import MainMenuView
from view.typing_view import TypingView
from view.history_view import HistoryView

class MainView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SepuluhJari — Latihan Mengetik")
        self.resize(1080, 720)
        self.setMinimumSize(800, 560)

        # Widget pusat sebagai container QStackedWidget
        central = QWidget()
        self.setCentralWidget(central)

        self.stacked_widget = QStackedWidget(central)

        # Semua halaman/view didaftarkan ke stacked widget
        self.login_view = LoginView()
        self.register_view = RegisterView()
        self.mainmenu_View = MainMenuView()
        self.typing_view = TypingView()
        self.history_view = HistoryView()

        self.stacked_widget.addWidget(self.login_view)
        self.stacked_widget.addWidget(self.register_view)
        self.stacked_widget.addWidget(self.mainmenu_View)
        self.stacked_widget.addWidget(self.typing_view)
        self.stacked_widget.addWidget(self.history_view)

        layout = QVBoxLayout(central)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.stacked_widget)

        # Status bar wajib: menampilkan nama & NIM semua anggota (tidak bisa diedit)
        status_bar = QStatusBar()
        self.setStatusBar(status_bar)
        status_bar.showMessage(
            "👤 M. Khalid Al Rejeki — F1D02310122   |   👤 Azizah Indriani Putri — F1D02310041   |   👤 Alya Dwi Pangesti — F1D02310104"
        )
        status_bar.setFixedHeight(26)

        # Menu bar wajib
        self._setup_menu_bar()

        # Simpan referensi tema aktif
        self._current_theme = "dark"

    def _setup_menu_bar(self):
        menu_bar = self.menuBar()

        # Menu File
        file_menu = menu_bar.addMenu("File")
        exit_action = QAction("Keluar", self)
        exit_action.setShortcut("Ctrl+Q")
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)

        # Menu Tema (fitur tambahan: dark/light mode)
        theme_menu = menu_bar.addMenu("Tema")
        self.dark_action = QAction("🌙 Mode Gelap", self)
        self.dark_action.triggered.connect(lambda: self._apply_theme("dark"))
        theme_menu.addAction(self.dark_action)

        self.light_action = QAction("☀️ Mode Terang", self)
        self.light_action.triggered.connect(lambda: self._apply_theme("light"))
        theme_menu.addAction(self.light_action)

        # Menu Help
        help_menu = menu_bar.addMenu("Help")
        about_action = QAction("Tentang Aplikasi", self)
        about_action.triggered.connect(self._show_about)
        help_menu.addAction(about_action)

    def _apply_theme(self, theme_name):
        from PySide6.QtWidgets import QApplication
        qss_file = f"style_{theme_name}.qss"
        try:
            with open(qss_file, "r") as f:
                QApplication.instance().setStyleSheet(f.read())
            self._current_theme = theme_name
        except FileNotFoundError:
            QMessageBox.warning(self, "Tema", f"File {qss_file} tidak ditemukan.")

    def toggle_theme(self):
        new_theme = "light" if self._current_theme == "dark" else "dark"
        self._apply_theme(new_theme)

    def _show_about(self):
        QMessageBox.information(
            self, "Tentang SepuluhJari",
            "SepuluhJari v1.0\n\n"
            "Aplikasi latihan mengetik berbasis PySide6.\n"
            "Menggunakan API kutipan inspiratif bahasa Indonesia\n"
            "dari https://quotes.liupurnomo.com\n\n"
            "Final Project — Pemrograman Visual 2025/2026"
        )

    # Navigasi antar halaman via QStackedWidget
    def show_login(self):
        self.stacked_widget.setCurrentWidget(self.login_view)

    def show_register(self):
        self.stacked_widget.setCurrentWidget(self.register_view)

    def show_main_menu(self):
        self.stacked_widget.setCurrentWidget(self.mainmenu_View)

    def show_typing(self):
        self.stacked_widget.setCurrentWidget(self.typing_view)

    def show_history(self):
        self.stacked_widget.setCurrentWidget(self.history_view)

    def show_message(self, title, message, is_error=False):
        if is_error:
            QMessageBox.warning(self, title, message)
        else:
            QMessageBox.information(self, title, message)