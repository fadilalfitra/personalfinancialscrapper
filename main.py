import sys
import io
import re
import pandas as pd
import pikepdf
import pdfplumber
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from PySide6.QtCore import Qt

# Import your generated UI file
from ui_starter import Ui_input_type


class FinanceTrackerApp(QMainWindow, Ui_input_type):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("BPS Finance ETL Tool")

        # 1. Store the resulting DataFrame here so both buttons can see it
        self.final_df = None

        # 2. UI Setup
        self.file_pass.setEchoMode(self.file_pass.EchoMode.Password)
        self.download_btn.setEnabled(False)  # Keep disabled until data is ready

        # 3. Connect Buttons
        self.pushButton.clicked.connect(self.handle_browse)
        self.generate_btn.clicked.connect(self.handle_generate)
        self.download_btn.clicked.connect(self.handle_download)

    def handle_browse(self):
        path, _ = QFileDialog.getOpenFileName(self, "Pilih E-Statement", "", "PDF (*.pdf);;Excel (*.xlsx)")
        if path:
            self.FilePathLineEdit.setText(path)

    def handle_generate(self):
        input_path = self.FilePathLineEdit.text()
        password = self.file_pass.text()
        bank_type = self.combo_file_type.currentText()

        if not input_path:
            QMessageBox.warning(self, "Peringatan", "Pilih file terlebih dahulu!")
            return

        try:
            # Step A: Decrypt to Memory Stream
            pdf_stream = self.get_unprotected_pdf_stream(input_path, password)

            if pdf_stream:
                # Step B: Run your Scraper Logic
                self.final_df = self.extract_table_from_stream(pdf_stream)

                if not self.final_df.empty:
                    QMessageBox.information(self, "Sukses", f"Berhasil mengekstrak {len(self.final_df)} transaksi!")
                    self.download_btn.setEnabled(True)  # Unlock the download button
                else:
                    QMessageBox.warning(self, "Data Kosong", "Tidak ada transaksi yang ditemukan.")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memproses: {str(e)}")

    def handle_download(self):
        """Action for the Download Button: Saves the DataFrame to Excel."""
        if self.final_df is None or self.final_df.empty:
            return

        # Open a 'Save As' dialog
        save_path, _ = QFileDialog.getSaveFileName(
            self, "Simpan Hasil Excel", "Recap_Mandiri.xlsx", "Excel Files (*.xlsx)"
        )

        if save_path:
            try:
                # This is where the file is actually created
                self.final_df.to_excel(save_path, index=False)
                QMessageBox.information(self, "Selesai", f"File berhasil disimpan di:\n{save_path}")
            except Exception as e:
                QMessageBox.critical(self, "Save Error", f"Gagal menyimpan file: {str(e)}")

    # --- HELPER FUNCTIONS ---

    def get_unprotected_pdf_stream(self, input_path, password):
        try:
            with pikepdf.open(input_path, password=password) as pdf:
                pdf_stream = io.BytesIO()
                pdf.save(pdf_stream)
                pdf_stream.seek(0)
                return pdf_stream
        except pikepdf.PasswordError:
            QMessageBox.critical(self, "Password Error", "Password salah!")
            return None

    def extract_table_from_stream(self, pdf_stream):
        """Your updated scraper logic using BytesIO stream."""
        all_extracted_physical_lines = []
        col_x_ranges = [(0, 40), (40, 100), (100, 350), (350, 450), (450, 550)]

        with pdfplumber.open(pdf_stream) as pdf:
            for page in pdf.pages:
                page_tokens = page.extract_words(x_tolerance=2, y_tolerance=2)

                # ... [Insert your line_groups and token sorting logic here] ...
                # (I'm skipping the full code for brevity, but use your previous scraper code here)

        # After processing, return the DataFrame
        # return pd.DataFrame(final_logical_rows, columns=['tanggal', 'uraian', 'nominal', 'saldo'])

        # Temporary dummy for you to test the button flow:
        return pd.DataFrame({'Test': ['Data Success']})


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FinanceTrackerApp()
    window.show()
    sys.exit(app.exec())