from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QTextEdit, QPushButton, QProgressBar, QFrame
)
from PySide6.QtCore import Qt, Signal, QTimer, QElapsedTimer
from PySide6.QtGui import QTextCharFormat, QColor, QFont

class TypingView(QWidget):
    session_finished = Signal(float, float, int, str, str)
    back_to_menu = Signal()
    request_new_quote = Signal()

    def __init__(self):
        super().__init__()
        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self._tick)
        self.elapsed_timer = QElapsedTimer()
        self.elapsed_ms = 0
        self.current_quote = ""
        self.current_author = ""
        self.is_running = False
        self._last_wpm = 0.0
        self.time_limit = 10  # batas waktu dalam detik
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(80, 30, 80, 30)
        main_layout.setSpacing(0)

        # Top bar
        top_bar = QHBoxLayout()
        self.back_btn = QPushButton("← Kembali")
        self.back_btn.setObjectName("backBtn")
        self.back_btn.setFixedWidth(110)
        self.back_btn.clicked.connect(self._on_back)
        top_bar.addWidget(self.back_btn)
        top_bar.addStretch()
        page_title = QLabel("⌨  SepuluhJari")
        page_title.setObjectName("pageTitle")
        page_title.setAlignment(Qt.AlignCenter)
        top_bar.addWidget(page_title)
        top_bar.addStretch()
        self.new_quote_btn = QPushButton("↻ Kutipan Baru")
        self.new_quote_btn.setObjectName("accentBtn")
        self.new_quote_btn.setFixedWidth(130)
        self.new_quote_btn.clicked.connect(self._on_new_quote)
        top_bar.addWidget(self.new_quote_btn)
        main_layout.addLayout(top_bar)
        main_layout.addSpacing(24)

        # Stats
        stats_frame = QFrame()
        stats_frame.setObjectName("statsFrame")
        stats_layout = QHBoxLayout(stats_frame)
        stats_layout.setSpacing(0)
        self._wpm_val = self._acc_val = self._time_val = None
        for label_text, attr, default in [
            ("WPM", "_wpm_val", "0"),
            ("Akurasi", "_acc_val", "100%"),
            ("Waktu", "_time_val", "00:00"),
        ]:
            col = QVBoxLayout()
            col.setAlignment(Qt.AlignCenter)
            val = QLabel(default)
            val.setObjectName("statValue")
            val.setAlignment(Qt.AlignCenter)
            lbl = QLabel(label_text)
            lbl.setObjectName("statLabel")
            lbl.setAlignment(Qt.AlignCenter)
            col.addWidget(val)
            col.addWidget(lbl)
            setattr(self, attr, val)
            stats_layout.addStretch()
            stats_layout.addLayout(col)
        stats_layout.addStretch()
        main_layout.addWidget(stats_frame)
        main_layout.addSpacing(8)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setFixedHeight(4)
        self.progress_bar.setObjectName("typingProgress")
        main_layout.addWidget(self.progress_bar)
        main_layout.addSpacing(20)

        # Author
        self.author_label = QLabel("Memuat kutipan dari API...")
        self.author_label.setAlignment(Qt.AlignCenter)
        self.author_label.setObjectName("authorLabel")
        main_layout.addWidget(self.author_label)
        main_layout.addSpacing(16)

        # Quote display (monkeytype style)
        self.quote_display = QTextEdit()
        self.quote_display.setReadOnly(True)
        self.quote_display.setObjectName("quoteDisplay")
        self.quote_display.setFont(QFont("Consolas", 18))
        self.quote_display.setFixedHeight(140)
        self.quote_display.mousePressEvent = lambda e: self.input_field.setFocus()
        main_layout.addWidget(self.quote_display)
        main_layout.addSpacing(16)

        # Input field
        self.input_field = QTextEdit()
        self.input_field.setFixedHeight(80)
        self.input_field.setObjectName("inputField")
        self.input_field.setFont(QFont("Consolas", 16))
        self.input_field.setPlaceholderText("Mulai mengetik di sini...")
        self.input_field.textChanged.connect(self._on_text_changed)
        main_layout.addWidget(self.input_field)
        main_layout.addSpacing(12)

        # Reset button
        reset_row = QHBoxLayout()
        reset_row.addStretch()
        self.reset_btn = QPushButton("⟳  Reset")
        self.reset_btn.setObjectName("backBtn")
        self.reset_btn.setFixedWidth(110)
        self.reset_btn.clicked.connect(self.reset_session)
        reset_row.addWidget(self.reset_btn)
        main_layout.addLayout(reset_row)
        main_layout.addStretch()

    def set_quote(self, quote_text, author):
        self.current_quote = quote_text
        self.current_author = author
        self.author_label.setText(f"— {author}")
        self.progress_bar.setMaximum(len(quote_text))
        self.progress_bar.setValue(0)
        self.reset_session()
        self._render_quote("")

    def show_loading(self, loading=True):
        if loading:
            self.author_label.setText("Mengambil kutipan dari API...")
            self.quote_display.setPlainText("Harap tunggu...")
            self.input_field.setEnabled(False)
            self.new_quote_btn.setEnabled(False)
        else:
            self.input_field.setEnabled(True)
            self.new_quote_btn.setEnabled(True)
            self.input_field.setFocus()

    def reset_session(self):
        self.timer.stop()
        self.elapsed_ms = 0
        self.is_running = False
        self._last_wpm = 0.0
        self.input_field.blockSignals(True)
        self.input_field.clear()
        self.input_field.blockSignals(False)
        self._update_timer_display(self.time_limit)  # mulai dari 10
        self._wpm_val.setText("0")
        self._acc_val.setText("100%")
        self.progress_bar.setValue(0)
        self._render_quote("")

    def _on_back(self):
        self.reset_session()
        self.back_to_menu.emit()

    def _on_new_quote(self):
        self.reset_session()
        self.request_new_quote.emit()

    def _on_text_changed(self):
        typed = self.input_field.toPlainText()

        if not self.is_running and typed:
            self.is_running = True
            self.elapsed_timer.start()
            self.timer.start()

        self._render_quote(typed)

        correct = sum(1 for a, b in zip(typed, self.current_quote) if a == b)
        accuracy = (correct / len(typed) * 100) if typed else 100.0
        self._acc_val.setText(f"{accuracy:.1f}%")
        self.progress_bar.setValue(min(len(typed), len(self.current_quote)))

        if typed == self.current_quote:
            self.timer.stop()
            self.is_running = False
            total_seconds = self.elapsed_timer.elapsed() / 1000.0
            final_seconds = max(int(total_seconds), 1)
            # Pakai _last_wpm dari tick terakhir, bukan hitung ulang
            wpm = self._last_wpm if self._last_wpm > 0 else self._calc_wpm(len(typed), total_seconds)
            self.session_finished.emit(wpm, accuracy, final_seconds, self.current_quote, self.current_author)

    def _render_quote(self, typed_text):
        self.quote_display.clear()
        cursor = self.quote_display.textCursor()

        fmt_correct = QTextCharFormat()
        fmt_correct.setForeground(QColor("#e2b714"))

        fmt_wrong = QTextCharFormat()
        fmt_wrong.setForeground(QColor("#ca4754"))
        fmt_wrong.setBackground(QColor("#3d1f22"))

        fmt_pending = QTextCharFormat()
        fmt_pending.setForeground(QColor("#646669"))

        fmt_cursor = QTextCharFormat()
        fmt_cursor.setForeground(QColor("#d1d0c5"))
        fmt_cursor.setUnderlineStyle(QTextCharFormat.SingleUnderline)

        for i, char in enumerate(self.current_quote):
            if i < len(typed_text):
                cursor.insertText(char, fmt_correct if typed_text[i] == char else fmt_wrong)
            elif i == len(typed_text):
                cursor.insertText(char, fmt_cursor)
            else:
                cursor.insertText(char, fmt_pending)

    def _tick(self):
        if self.is_running:
            self.elapsed_ms = self.elapsed_timer.elapsed()
            elapsed_seconds = self.elapsed_ms / 1000.0
            remaining = self.time_limit - elapsed_seconds
            
            if remaining <= 0:
                # Waktu habis
                self.timer.stop()
                self.is_running = False
                typed = self.input_field.toPlainText()
                correct = sum(1 for a, b in zip(typed, self.current_quote) if a == b)
                accuracy = (correct / len(typed) * 100) if typed else 0.0
                wpm = self._last_wpm if self._last_wpm > 0 else 0.0
                self._update_timer_display(0)
                self.input_field.setEnabled(False)
                self.session_finished.emit(wpm, accuracy, self.time_limit, self.current_quote, self.current_author)
            else:
                # Update countdown
                self._update_timer_display(int(remaining) + 1)
                typed = self.input_field.toPlainText()
                if elapsed_seconds > 0:
                    wpm = self._calc_wpm(len(typed), elapsed_seconds)
                    self._last_wpm = wpm
                    self._wpm_val.setText(str(int(wpm)))

    def _calc_wpm(self, char_count, seconds):
        if seconds <= 0:
            return 0.0
        return round((char_count / 5.0) / (seconds / 60.0), 1)

    def _update_timer_display(self, seconds):
        self._time_val.setText(f"00:{seconds:02d}")