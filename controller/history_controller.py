import os
from PySide6.QtWidgets import QMessageBox, QFileDialog
from PySide6.QtCore import Qt

class HistoryController:
    def __init__(self, view, history_view, model, user_id, username, user_model):
        self.view = view
        self.history_view = history_view
        self.model = model
        self.user_id = user_id
        self.user_model = user_model
        self.username = username
        self.current_sort_index = 0 

        self.history_view.export_csv_requested.connect(self._on_export_csv)
        self.history_view.export_pdf_requested.connect(self._on_export_pdf)
        self.history_view.delete_session_requested.connect(self._on_delete_session)
        self.history_view.sort_combo.currentIndexChanged.connect(self._on_sort_changed)
        self.history_view.search_input.textChanged.connect(self._on_search_changed)

 
        if self.history_view.sort_combo.count() == 4: 
            self.history_view.sort_combo.addItem(" Tampilkan Sesi Saya ")

    def load_data(self):
        if self.current_sort_index == 4:
            raw_sessions = self.model.get_all_sessions_global() 
        
            formatted_sessions = []
            for row in raw_sessions:
                sid, uname, wpm, accuracy, duration, quote_text, author, played_at, full_name = row  # ← tambah full_name
                if uname == self.username:
                    try:
                        wpm = float(wpm)
                        accuracy = float(accuracy)
                        duration = int(duration)
                    except (ValueError, TypeError):
                        pass
                    formatted_sessions.append((sid, uname, wpm, accuracy, duration, quote_text, author, played_at, full_name))  # ← tambah full_name
            
            formatted_sessions.sort(key=lambda x: x[7], reverse=True)

        else:
            raw_sessions = self.model.get_all_sessions_global()
            formatted_sessions = []
            for row in raw_sessions:
                sid, uname, wpm, accuracy, duration, quote_text, author, played_at, full_name = row  # ← tambah full_name
                try:
                    wpm = float(wpm)
                    accuracy = float(accuracy)
                    duration = int(duration)
                except (ValueError, TypeError):
                    pass
                formatted_sessions.append((sid, uname, wpm, accuracy, duration, quote_text, author, played_at, full_name))  # ← tambah full_name

            if self.current_sort_index == 0:  
                formatted_sessions.sort(key=lambda x: x[7], reverse=True)
            elif self.current_sort_index == 1: 
                formatted_sessions.sort(key=lambda x: x[2], reverse=True)
            elif self.current_sort_index == 2: 
                formatted_sessions.sort(key=lambda x: x[2], reverse=False)
            elif self.current_sort_index == 3: 
                formatted_sessions.sort(key=lambda x: x[3], reverse=True)

        self.history_view.load_sessions(formatted_sessions)
        
        self._on_search_changed(self.history_view.search_input.text())
        
        if self.user_id is not None:
            try:
                total = self.model.get_total_sessions(self.user_id)
                avg_acc = float(self.model.get_avg_accuracy(self.user_id))
                profile = self.user_model.get_profile(self.username)
                best_wpm = float(profile["best_wpm"]) if profile else 0.0
            except (ValueError, TypeError):
                total, best_wpm, avg_acc = 0, 0.0, 0.0
            self.history_view.update_summary(total, best_wpm, avg_acc)

    def _on_search_changed(self, text):
        self.history_view.proxy_model.setFilterKeyColumn(-1)
        self.history_view.proxy_model.setFilterFixedString(text)

    def _on_sort_changed(self, index):
        self.current_sort_index = index
        self.load_data() 

    def _on_delete_session(self, session_id):
        user_id = self.model.get_session_user_id(session_id) 
        self.model.delete_session(session_id)

        if user_id is not None:
            new_best = self.model.get_best_wpm(user_id)  
            self.user_model.set_best_wpm(user_id, new_best)  

        self.load_data()

    def _get_all_sessions_for_export(self):
        return self.history_view.get_currently_visible_data()

    def _on_export_csv(self):
        sessions = self._get_all_sessions_for_export()
        if not sessions:
            QMessageBox.information(self.history_view, "Info", "Belum ada data untuk diekspor.")
            return

        download_path = os.path.join(os.path.expanduser("~"), "Downloads")
        default_filename = os.path.join(download_path, "riwayat_latihan_terfilter.csv")

        from utils.exporter import export_to_csv
        filename, _ = QFileDialog.getSaveFileName(self.history_view, "Simpan CSV", default_filename, "CSV Files (*.csv)")
        if filename:
            try:
                export_to_csv(sessions, filename)
                QMessageBox.information(self.history_view, "Sukses", f"Data berhasil diekspor ke:\n{filename}")
            except Exception as e:
                QMessageBox.warning(self.history_view, "Error", f"Gagal ekspor: {e}")

    def _on_export_pdf(self):
        sessions = self._get_all_sessions_for_export()
        if not sessions:
            QMessageBox.information(self.history_view, "Info", "Belum ada data untuk diekspor.")
            return

        download_path = os.path.join(os.path.expanduser("~"), "Downloads")
        default_filename = os.path.join(download_path, "laporan_riwayat_terfilter.pdf")

        from utils.exporter import export_to_pdf
        filename, _ = QFileDialog.getSaveFileName(self.history_view, "Simpan PDF", default_filename, "PDF Files (*.pdf)")
        if filename:
            result_path, err = export_to_pdf(sessions, "Riwayat_Terfilter", filename)
            if err:
                QMessageBox.warning(self.history_view, "Error", err)
            else:
                QMessageBox.information(self.history_view, "Sukses", f"Laporan berhasil diekspor ke:\n{result_path}")