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
        main_layout.setContentsMargins(40, 25, 40, 25)
        main_layout.setSpacing(18)

        top_bar = QHBoxLayout()
        self.back_btn = QPushButton("← Kembali ke Menu")
        self.back_btn.setObjectName("backBtn")
        self.back_btn.setFixedWidth(150)
        self.back_btn.clicked.connect(self.back_to_menu.emit)
        top_bar.addWidget(self.back_btn)

        title = QLabel(" Kinerja & Riwayat Latihan")
        title.setObjectName("pageTitle")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 22px; font-weight: bold; color: #e2b714;")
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

        summary_frame = QFrame()
        summary_frame.setObjectName("summaryFrame")

        summary_layout = QHBoxLayout(summary_frame)
        summary_layout.setSpacing(30)

        self._total_val = self._make_summary_card(summary_layout, " Total Sesi", "0")
        self._bestwpm_val = self._make_summary_card(summary_layout, " WPM Terbaik", "0.0")
        self._avgacc_val = self._make_summary_card(summary_layout, " Rata-rata Akurasi", "0.0%")
        main_layout.addWidget(summary_frame)

        filter_row = QHBoxLayout()
        filter_row.setSpacing(12)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("    Cari berdasarkan User, Kutipan, atau Penulis...")
        self.search_input.textChanged.connect(self._apply_filter)
        filter_row.addWidget(self.search_input, stretch=2)

        self.sort_combo = QComboBox()
        self.sort_combo.addItems([
            " Urutkan: Terbaru",
            " Urutkan: WPM Tertinggi",
            " Urutkan: WPM Terendah",
            " Urutkan: Akurasi Tertinggi",
        ])
        self.sort_combo.setFixedWidth(220)
        filter_row.addWidget(self.sort_combo)

        self.delete_btn = QPushButton("Hapus Terpilih")
        self.delete_btn.setObjectName("deleteBtn")
        self.delete_btn.setFixedWidth(140)
        self.delete_btn.clicked.connect(self._on_delete)
        filter_row.addWidget(self.delete_btn)
        main_layout.addLayout(filter_row)

        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels(
            ["No", " User", " Nama Lengkap", " WPM", " Akurasi (%)", " Durasi (s)", " Penulis", " Kutipan", " Waktu"]
        )

        self.proxy_model = QSortFilterProxyModel()
        self.proxy_model.setSourceModel(self.table_model)
        self.proxy_model.setFilterCaseSensitivity(Qt.CaseInsensitive)
        self.proxy_model.setFilterKeyColumn(-1) 

        self.table_view = QTableView()
        self.table_view.setModel(self.proxy_model)
        self.table_view.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table_view.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table_view.setSortingEnabled(False) 
        
        header = self.table_view.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.Stretch)  # Kutipan: index 6 -> 7
        
        self.table_view.verticalHeader().setVisible(False)
        self.table_view.setAlternatingRowColors(True)
        self.table_view.setObjectName("historyTable")
        main_layout.addWidget(self.table_view)

    def _make_summary_card(self, parent_layout, label_text, default_val):
        card_box = QWidget()
        col = QVBoxLayout(card_box)
        col.setContentsMargins(0, 0, 0, 0)
        col.setSpacing(4)
        col.setAlignment(Qt.AlignCenter)
        
        val = QLabel(default_val)
        val.setAlignment(Qt.AlignCenter)
        val.setFont(QFont("Segoe UI", 24, QFont.Bold))
        val.setStyleSheet("color: #e2b714; background: transparent;") 
        
        lbl = QLabel(label_text)
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("color: #646669; font-size: 13px; font-weight: bold; background: transparent;")
        
        col.addWidget(val)
        col.addWidget(lbl)
        
        parent_layout.addStretch()
        parent_layout.addWidget(card_box)
        parent_layout.addStretch()
        return val

    def load_sessions(self, sessions):
        self.table_model.removeRows(0, self.table_model.rowCount())
        self._session_ids = []
        
        for i, row in enumerate(sessions):
            sid, username, wpm, accuracy, duration, quote_text, author, played_at, full_name = row
            self._session_ids.append(sid)
            
            display_quote = quote_text if len(quote_text) <= 50 else quote_text[:50] + "..."
            
            items = [
                QStandardItem(str(i + 1)), 
                QStandardItem(str(username)),
                QStandardItem(str(full_name) if full_name else "-"),
                QStandardItem(f"{wpm:.1f}"),
                QStandardItem(f"{accuracy:.1f}"),
                QStandardItem(str(duration)),
                QStandardItem(author),
                QStandardItem(display_quote),
                QStandardItem(str(played_at)),
            ]
            
            items[0].setData(sid, Qt.UserRole)
            items[7].setData(quote_text, Qt.UserRole)  
            
            for item in items:
                item.setTextAlignment(Qt.AlignCenter)
            
            items[1].setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            items[2].setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)  # full_name
            items[6].setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)  # author: 5 -> 6
            items[7].setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)  # kutipan: 6 -> 7
            
            self.table_model.appendRow(items)

    def update_summary(self, total, best_wpm, avg_acc):
        self._total_val.setText(str(total))
        self._bestwpm_val.setText(f"{best_wpm:.1f}")
        self._avgacc_val.setText(f"{avg_acc:.1f}%")

    def _apply_filter(self, text):

        self.proxy_model.setFilterKeyColumn(-1)
        self.proxy_model.setFilterFixedString(text)

    def _on_delete(self):
        indexes = self.table_view.selectionModel().selectedRows()
        if not indexes:
            QMessageBox.information(self, "Info", "Pilih baris yang ingin dihapus terlebih dahulu.")
            return
        confirm = QMessageBox.question(
            self, "Konfirmasi Hapus",
            f"💡 Yakin ingin menghapus {len(indexes)} sesi latihan terpilih?",
            QMessageBox.Yes | QMessageBox.No
        )
        if confirm == QMessageBox.Yes:
            for index in indexes:
                src = self.proxy_model.mapToSource(index)
                item = self.table_model.item(src.row(), 0)
                if item:
                    self.delete_session_requested.emit(item.data(Qt.UserRole))

    def get_currently_visible_data(self):
        """Mengambil data yang saat ini lolos filter/pencarian langsung dari tampilan tabel"""
        visible_data = []
        
        for row in range(self.proxy_model.rowCount()):
            proxy_index_no = self.proxy_model.index(row, 0)
            src_index_no = self.proxy_model.mapToSource(proxy_index_no)
            item_no = self.table_model.item(src_index_no.row(), 0)
            sid = item_no.data(Qt.UserRole) if item_no else None
            
            proxy_index_quote = self.proxy_model.index(row, 7)
            src_index_quote = self.proxy_model.mapToSource(proxy_index_quote)
            item_quote = self.table_model.item(src_index_quote.row(), 7)
            quote_text = item_quote.data(Qt.UserRole) if item_quote else proxy_index_quote.data(Qt.DisplayRole)

            username = self.proxy_model.index(row, 1).data(Qt.DisplayRole)
            full_name = self.proxy_model.index(row, 2).data(Qt.DisplayRole)
            wpm = self.proxy_model.index(row, 3).data(Qt.DisplayRole)
            accuracy = self.proxy_model.index(row, 4).data(Qt.DisplayRole)
            duration = self.proxy_model.index(row, 5).data(Qt.DisplayRole)
            author = self.proxy_model.index(row, 6).data(Qt.DisplayRole)
            played_at = self.proxy_model.index(row, 8).data(Qt.DisplayRole)
            
            ordered_row = (sid, username, full_name, wpm, accuracy, duration, quote_text, author, played_at)
            visible_data.append(ordered_row)
            
        return visible_data