from PySide6.QtWidgets import QMessageBox, QFileDialog

class HistoryController:
    def __init__(self, view, history_view, model, user_id, username):
        self.view = view
        self.history_view = history_view
        self.model = model
        self.user_id = user_id
        self.username = username

        self.history_view.export_csv_requested.connect(self._on_export_csv)
        self.history_view.export_pdf_requested.connect(self._on_export_pdf)
        self.history_view.delete_session_requested.connect(self._on_delete_session)

    def load_data(self):
        if self.user_id is None:
            return
        sessions = self.model.get_sessions_by_user(self.user_id)
        self.history_view.load_sessions(sessions)
        self.history_view.update_summary(
            self.model.get_total_sessions(self.user_id),
            self.model.get_best_wpm(self.user_id),
            self.model.get_avg_accuracy(self.user_id),
        )

    def _on_delete_session(self, session_id):
        self.model.delete_session(session_id)
        self.load_data()

    def _on_export_csv(self):
        if self.user_id is None:
            return
        sessions = self.model.get_sessions_by_user(self.user_id)
        if not sessions:
            QMessageBox.information(self.history_view, "Info", "Belum ada data untuk diekspor.")
            return

        from utils.exporter import export_to_csv
        filename, _ = QFileDialog.getSaveFileName(
            self.history_view, "Simpan CSV",
            f"riwayat_{self.username}.csv",
            "CSV Files (*.csv)"
        )
        if filename:
            try:
                export_to_csv(sessions, filename)
                QMessageBox.information(self.history_view, "Sukses", f"Data berhasil diekspor ke:\n{filename}")
            except Exception as e:
                QMessageBox.warning(self.history_view, "Error", f"Gagal ekspor: {e}")

    def _on_export_pdf(self):
        if self.user_id is None:
            return
        sessions = self.model.get_sessions_by_user(self.user_id)
        if not sessions:
            QMessageBox.information(self.history_view, "Info", "Belum ada data untuk diekspor.")
            return

        from utils.exporter import export_to_pdf
        filename, _ = QFileDialog.getSaveFileName(
            self.history_view, "Simpan PDF",
            f"laporan_{self.username}.pdf",
            "PDF Files (*.pdf)"
        )
        if filename:
            result_path, err = export_to_pdf(sessions, self.username, filename)
            if err:
                QMessageBox.warning(self.history_view, "Error", err)
            else:
                QMessageBox.information(self.history_view, "Sukses", f"Laporan berhasil diekspor ke:\n{result_path}")