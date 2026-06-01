import urllib.request
import json
from PySide6.QtCore import QThread, Signal

class QuoteApiWorker(QThread):
    # Signal dikirim saat berhasil
    quote_ready = Signal(str, str)
    # Signal dikirim saat gagal
    error_occurred = Signal(str)

    API_URL = "https://quotes.liupurnomo.com/api/quotes/random"

    def run(self):
        try:
            req = urllib.request.Request(
                self.API_URL,
                headers={"User-Agent": "SepuluhJari/1.0"}
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                raw = response.read().decode("utf-8")
                data = json.loads(raw)

            quote_data = data.get("data", {})
            text = quote_data.get("text", "").strip()
            author = quote_data.get("author", "Tidak diketahui").strip()

            if not text:
                self.error_occurred.emit("Quote kosong dari API.")
            else:
                self.quote_ready.emit(text, author)

        except Exception as e:
            self.error_occurred.emit(f"Gagal mengambil kutipan: {e}")