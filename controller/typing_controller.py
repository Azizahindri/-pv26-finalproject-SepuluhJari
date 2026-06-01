import random
from utils.api_worker import QuoteApiWorker

# Kutipan fallback jika API tidak bisa diakses
FALLBACK_QUOTES = [
    ("Belajar tanpa berpikir itu sia-sia, berpikir tanpa belajar itu berbahaya.", "Confucius"),
    ("Orang yang tidak pernah membuat kesalahan tidak pernah mencoba sesuatu yang baru.", "Albert Einstein"),
    ("Kesuksesan adalah hasil dari persiapan, kerja keras, dan belajar dari kegagalan.", "Colin Powell"),
    ("Pendidikan adalah senjata paling kuat yang bisa kamu gunakan untuk mengubah dunia.", "Nelson Mandela"),
    ("Jangan takut untuk mencoba hal baru, karena hidup yang sesungguhnya dimulai di luar zona nyaman.", "Anonim"),
]

class TypingController:
    def __init__(self, view, typing_view, model, user_id, username):
        self.view = view
        self.typing_view = typing_view
        self.model = model
        self.user_id = user_id
        self.username = username
        self.api_worker = None

        # Hubungkan sinyal dari typing_view ke handler
        self.typing_view.session_finished.connect(self._on_session_finished)
        self.typing_view.request_new_quote.connect(self.fetch_quote)

    def fetch_quote(self):
        self.typing_view.show_loading(True)

        # Hentikan worker lama jika masih berjalan
        if self.api_worker and self.api_worker.isRunning():
            self.api_worker.quit()
            self.api_worker.wait()

        # Worker berjalan di thread terpisah agar UI tidak freeze
        self.api_worker = QuoteApiWorker()
        self.api_worker.quote_ready.connect(self._on_quote_ready)
        self.api_worker.error_occurred.connect(self._on_quote_error)
        self.api_worker.start()

    def _on_quote_ready(self, text, author):
        self.typing_view.show_loading(False)
        self.typing_view.set_quote(text, author)

    def _on_quote_error(self, error_msg):
        # Jika API gagal, pakai kutipan fallback agar latihan tetap bisa berjalan
        text, author = random.choice(FALLBACK_QUOTES)
        self.typing_view.show_loading(False)
        self.typing_view.set_quote(text, f"{author} (offline)")

    def _on_session_finished(self, wpm, accuracy, duration, quote_text, author):
        # Simpan hasil sesi ke database hanya jika user sudah login
        if self.user_id is not None:
            self.model.save_session(
                self.user_id, self.username,
                wpm, accuracy, duration, quote_text, author
            )

        # Tampilkan dialog hasil via QDialog
        from view.result_dialog import ResultDialog
        dialog = ResultDialog(wpm, accuracy, duration, self.typing_view)
        result = dialog.exec()

        if result == ResultDialog.Accepted:
            # Pengguna memilih Main Lagi
            self.fetch_quote()
        else:
            # Pengguna memilih Menu Utama
            self.typing_view.back_to_menu.emit()