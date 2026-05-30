class MainMenuController:
    def __init__(self, view):
        self.view = view

        #navigasi juga
        self.view.mainmenu_View.play_requested.connect(self.handle_play)
        self.view.mainmenu_View.leaderboard_requested.connect(self.handle_leaderboard)
        self.view.mainmenu_View.logout_requested.connect(self.handle_logout)

    def handle_play(self):
        self.view.show_message("Info", "Halaman Main belum dibuat.")

    def handle_leaderboard(self):
        self.view.show_message("Info", "Halaman Leaderboard belum dibuat.")

    def handle_logout(self):
        self.view.show_login()
        

