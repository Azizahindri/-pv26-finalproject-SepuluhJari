class MainMenuController:
    def __init__(self, view, typing_controller=None, history_controller=None):
        self.view = view
        self.typing_controller = typing_controller
        self.history_controller = history_controller

        # Hubungkan tombol menu utama ke handler
        self.view.mainmenu_View.play_requested.connect(self.handle_play)
        self.view.mainmenu_View.leaderboard_requested.connect(self.handle_leaderboard)
        self.view.mainmenu_View.logout_requested.connect(self.handle_logout)
        self.view.mainmenu_View.theme_toggle_requested.connect(self.view.toggle_theme)

        # Hubungkan tombol kembali di halaman latihan dan riwayat ke menu utama
        self.view.typing_view.back_to_menu.connect(self.view.show_main_menu)
        self.view.history_view.back_to_menu.connect(self.view.show_main_menu)

    def handle_play(self):
        self.view.show_typing()
        if self.typing_controller:
            self.typing_controller.fetch_quote()

    def handle_leaderboard(self):
        self.view.show_history()
        if self.history_controller:
            self.history_controller.load_data()

    def handle_logout(self):
        self.view.show_login()