from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QTableView, QLineEdit, QComboBox, QFrame, QMessageBox,
    QHeaderView, QAbstractItemView
)
from PySide6.QtCore import Qt, Signal, QSortFilterProxyModel
from PySide6.QtGui import QStandardItemModel, QStandardItem, QFont

class HistoryView(QWidget):
    back_to_menu = Signal()
    export_csv_requested = Signal()
    export_pdf_requested = Signal()
    delete_session_requested = Signal(int)

    def __init__(self):
        super().__init__()
        self._session_ids = []
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 20, 40, 20)
        main_layout.setSpacing(12)

        # Baris atas
        top_bar = QHBoxLayout()
        self.back_btn = QPushButton("← Kembali")
        self.back_btn.setObjectName("backBtn")
        self.back_btn.setFixedWidth(110)
        self.back_btn.clicked.connect(self.back_to_menu.emit)
        top_bar.addWidget(self.back_btn)

        title = QLabel("Dasbor Riwayat Latihan")
        title.setObjectName("pageTitle")
        title.setAlignment(Qt.AlignCenter)
        top_bar.addWidget(title, stretch=1)

        self.export_csv_btn = QPushButton("📄 Ekspor CSV")
        self.export_csv_btn.setObjectName("exportBtn")
        self.export_csv_btn.setFixedWidth(130)
        self.export_csv_btn.clicked.connect(self.export_csv_requested.emit)
        top_bar.addWidget(self.export_csv_btn)

        self.export_pdf_btn = QPushButton("📑 Ekspor PDF")
        self.export_pdf_btn.setObjectName("exportBtn")
        self.export_pdf_btn.setFixedWidth(130)
        self.export_pdf_btn.clicked.connect(self.export_pdf_requested.emit)
        top_bar.addWidget(self.export_pdf_btn)
        main_layout.addLayout(top_bar)

        # Kartu ringkasan statistik
        summary_frame = QFrame()
        summary_frame.setObjectName("summaryFrame")
        summary_layout = QHBoxLayout(summary_frame)
        summary_layout.setSpacing(0)

        self._total_val = self._make_summary_card(summary_layout, "Total Sesi", "0")
        self._bestwpm_val = self._make_summary_card(summary_layout, "WPM Terbaik", "0.0")
        self._avgacc_val = self._make_summary_card(summary_layout, "Rata-rata Akurasi", "0.0%")
        main_layout.addWidget(summary_frame)

        # Baris pencarian dan filter
        filter_row = QHBoxLayout()
        filter_row.setSpacing(8)

        search_lbl = QLabel("🔍")
        filter_row.addWidget(search_lbl)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Cari berdasarkan kutipan atau penulis...")
        self.search_input.textChanged.connect(self._apply_filter)
        filter_row.addWidget(self.search_input, stretch=2)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems([
            "Urutkan: Terbaru",
            "Urutkan: WPM Tertinggi",
            "Urutkan: WPM Terendah",
            "Urutkan: Akurasi Tertinggi",
        ])
        self.sort_combo.currentIndexChanged.connect(self._apply_sort)
        self.sort_combo.setFixedWidth(210)
        filter_row.addWidget(self.sort_combo)

        self.delete_btn = QPushButton("🗑 Hapus Terpilih")
        self.delete_btn.setObjectName("deleteBtn")
        self.delete_btn.setFixedWidth(140)
        self.delete_btn.clicked.connect(self._on_delete)
        filter_row.addWidget(self.delete_btn)
        main_layout.addLayout(filter_row)

        # QTableView dengan QStandardItemModel + QSortFilterProxyModel
        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(
            ["No", "WPM", "Akurasi (%)", "Durasi (s)", "Penulis", "Kutipan", "Waktu"]
        )

        self.proxy_model = QSortFilterProxyModel()
        self.proxy_model.setSourceModel(self.table_model)
        self.proxy_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        # Filter mencakup kolom Kutipan (5) dan Penulis (4)
        self.proxy_model.setFilterKeyColumn(-1)

        self.table_view = QTableView()
        self.table_view.setModel(self.proxy_model)
        self.table_view.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table_view.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table_view.setSortingEnabled(True)
        self.table_view.horizontalHeader().setStretchLastSection(False)
        self.table_view.horizontalHeader().setSectionResizeMode(5, QHeaderView.Stretch)
        self.table_view.verticalHeader().setVisible(False)
        self.table_view.setAlternatingRowColors(True)
        self.table_view.setObjectName("historyTable")
        main_layout.addWidget(self.table_view)

    def _make_summary_card(self, parent_layout, label_text, default_val):
        col = QVBoxLayout()
        col.setAlignment(Qt.AlignCenter)
        val = QLabel(default_val)
        val.setObjectName("summaryValue")
        val.setAlignment(Qt.AlignCenter)
        val.setFont(QFont("Consolas", 20, QFont.Bold))
        lbl = QLabel(label_text)
        lbl.setObjectName("summaryLabel")
        lbl.setAlignment(Qt.AlignCenter)
        col.addWidget(val)
        col.addWidget(lbl)
        parent_layout.addStretch()
        parent_layout.addLayout(col)
        return val

    def load_sessions(self, sessions):
        # sessions: (id, wpm, accuracy, duration, quote_text, author, played_at)
        self.table_model.removeRows(0, self.table_model.rowCount())
        self._session_ids = []
        for i, row in enumerate(sessions):
            sid, wpm, accuracy, duration, quote_text, author, played_at = row
            self._session_ids.append(sid)
            items = [
                QStandardItem(str(i + 1)),
                QStandardItem(f"{wpm:.1f}"),
                QStandardItem(f"{accuracy:.1f}"),
                QStandardItem(str(duration)),
                QStandardItem(author),
                QStandardItem(quote_text[:55] + ("..." if len(quote_text) > 55 else "")),
                QStandardItem(str(played_at)),
            ]
            # Simpan session_id asli di kolom No sebagai UserRole
            items[0].setData(sid, Qt.UserRole)
            for item in items:
                item.setTextAlignment(Qt.AlignCenter)
            items[5].setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            self.table_model.appendRow(items)

    def update_summary(self, total, best_wpm, avg_acc):
        self._total_val.setText(str(total))
        self._bestwpm_val.setText(f"{best_wpm:.1f}")
        self._avgacc_val.setText(f"{avg_acc:.1f}%")

    def _apply_filter(self, text):
        self.proxy_model.setFilterFixedString(text)

    def _apply_sort(self, index):
        sort_map = {
            0: (6, Qt.DescendingOrder),
            1: (1, Qt.DescendingOrder),
            2: (1, Qt.AscendingOrder),
            3: (2, Qt.DescendingOrder),
        }
        col, order = sort_map.get(index, (6, Qt.DescendingOrder))
        self.table_view.sortByColumn(col, order)

    def _on_delete(self):
        indexes = self.table_view.selectionModel().selectedRows()
        if not indexes:
            QMessageBox.information(self, "Info", "Pilih baris yang ingin dihapus terlebih dahulu.")
            return
        confirm = QMessageBox.question(
            self, "Konfirmasi Hapus",
            f"Yakin ingin menghapus {len(indexes)} sesi terpilih?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            for index in indexes:
                src = self.proxy_model.mapToSource(index)
                item = self.table_model.item(src.row(), 0)
                if item:
                    self.delete_session_requested.emit(item.data(Qt.UserRole))