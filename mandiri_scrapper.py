import pikepdf
import pdfplumber
import pandas as pd
import re

def remove_pdf_password(input_path, password, output_path):
    try:
        # Opens the encrypted file with the password
        with pikepdf.open(input_path, password=password) as pdf:
            # Saves it without any encryption/password
            pdf.save(output_path)
        print(f"Success! Unprotected file saved as: {output_path}")
    except pikepdf.PasswordError:
        print("Invalid password. Mandiri usually uses DDMMYYYY.")

def extract_table_from_tokens(pdf_path):
    all_extracted_physical_lines = []

    # 1. & 2. Modify col_x_ranges to include 'No' and set specified ranges
    col_x_ranges = [
            (0, 40),   # No (adjusted x-range)
            (40, 100),  # Tanggal (Date)
            (100, 350), # Keterangan (includes Time sometimes)
            (350, 450), # Nominal
            (450, 550)  # Saldo (up to page width, adjust as needed)
    ]


    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_tokens = page.extract_words(x_tolerance=2, y_tolerance=2)

            line_groups = {}
            for token in page_tokens:
                found_group = False
                for y_line_ref in list(line_groups.keys()):
                    if abs(token['top'] - y_line_ref) < 3:
                        line_groups[y_line_ref].append(token)
                        found_group = True
                        break
                if not found_group:
                    line_groups[token['top']] = [token]

            sorted_y_coords = sorted(line_groups.keys())
            #print('-----current line tokens----')
            for y_line_ref in sorted_y_coords:
                header_footer_keywords = [
                    "Personal Identity", "Account Identity", "Disclaimer", "Balance", "Page", 'e-Statement', 'Nama/Name',
                    "Printed on", "Total Transactions", "Statement Date", "Tanggal",
                    "Keterangan", "Nominal", "Saldo", "Halaman", "Dicetak pada", "Saldo Awal",
                    "Dana Masuk", "Dana Keluar", "Saldo Akhir", "Mandiri Call", "Menara Mandiri",
                    "Jalan Jenderal Sudirman", "KCP Teminabuan",
                    'PT Bank Mandiri (Persero) Tbk. berizin dan diawasi oleh Otoritas Jasa Keuangan (OJK) dan Bank Indonesia (BI),', 'serta merupakan peserta penjamin Lembaga Penjamin Simpanan (LPS)',
                    'Mandiri Call 14000',
                    'e-Statement ini', 'merupakan dokumen elektronik bersifat utuh','yang dihasilkan oleh sistem Bank Mandiri dan sah digunakan tanpa tanda tangan dari',
                    'pejabat Bank Mandri./This e-Statement is an electronic document issued by Bank Mandiri system and is valid for use without an official signature',
                    'from Bank Mandiri.',
                    'Segala bentuk penggunaan e-Statement ini menjadi tanggung jawab Nasabah sepenuhnya./All forms of usage of this e-Statement are the',
                    'ini adalah batas akhir transaksi anda', 'from Bank Mandiri.', "Customer's role", 'responsibility.', 'Nasabah dapat', 'mengajukan keberatan atas ketidaksesuaian informasi di e-Statement',
                    'dalam batas waktu 14 hari', 'kalender. /Customers can', 'regarding information discrepancies in the e-Statement within 14 calendar', 'days.', 'Nasabah tunduk',
                    "dan terikat pada Syarat dan Ketentuan Livin' yang dapat diakses melalui", 'laman resmi Bank', 'Mandiri./Customers are subject to','bound by the',
                    "Livin' Term and Conditions which can be accessed via the offical Bank", 'Mandiri website.', '(Persero) Tbk. berizin dan diawasi oleh Otoritas Jasa Keuangan (OJK) dan',
                    'Bank Indonesia (BI),','ini adalah batas akhir transaksi'

                ]
                current_line_tokens = sorted(line_groups[y_line_ref], key=lambda x: x['x0'])

                # 3. Initialize temp_cells with length 5
                temp_cells = [""] * len(col_x_ranges)

                # 4. Update extraction logic to assign words to 5 ranges
                for token in current_line_tokens:
                    token_x_center = (token['x0'] + token['x1']) / 2
                    for col_idx, (x_min, x_max) in enumerate(col_x_ranges):
                        if x_min <= token_x_center < x_max:
                            if temp_cells[col_idx]:
                                temp_cells[col_idx] += " "
                            temp_cells[col_idx] += token['text']
                            break
                # Now, filter these temp_cells before adding to all_extracted_physical_lines
                # Define keywords for non-transactional sections, including the newly added phrases
                line_text_for_check = " ".join(cell.strip() for cell in temp_cells)

                # Skip if it matches known header/footer keywords
                if any(keyword.lower() in line_text_for_check.lower() for keyword in header_footer_keywords):
                    continue


                if any(cell.strip() for cell in temp_cells):
                    all_extracted_physical_lines.append(temp_cells)

    #print("--- Extracted Physical Lines (after initial filtering) ---")
    #for line in all_extracted_physical_lines:
    #    print(line)
    #print("----------------------------------------------------------")

    # Final post-processing to create logical rows
    process_started = False
    final_logical_rows = []
    current_transaction = None

    # Regex for the specific date trigger: DD Mon YYYY (e.g., 03 Jan 2026)
    date_trigger_pattern = r'\d{1,2} [A-Za-z]{3} \d{4}'

    for p_line in all_extracted_physical_lines:
        no_part = p_line[0].strip()
        tanggal_part = p_line[1].strip()
        desc_part = p_line[2].strip()
        nominal_part = p_line[3].strip()
        saldo_part = p_line[4].strip()

        #FIND THE 1ST ROW
        # STEP 1: Wait for the first line with the specific date format
        if re.match(date_trigger_pattern, tanggal_part) and not process_started:
            process_started=True
            if process_started==True and len(final_logical_rows)<1:
                current_transaction = [tanggal_part, desc_part, nominal_part, saldo_part]
                final_logical_rows.append(current_transaction)
                #print('first arrow found')

                  # Since this is our first valid line, treat it as a new transaction start
            else:
                continue # Skip everything until the date pattern is found


        elif current_transaction:
            if re.match(r'^\s*\d{1,2} [A-Z][a-z]{2} \d{4} \d{2}:\d{2}:\d{2} WIB\s*$', current_transaction[0]):
                current_transaction= [tanggal_part, desc_part,nominal_part, saldo_part]
                final_logical_rows.append(current_transaction)

            elif current_transaction and len(final_logical_rows)>=1:
                if tanggal_part:
                    current_transaction[0] += " " + tanggal_part
                if desc_part:
                    current_transaction[1] += " " + desc_part
                if nominal_part:
                    current_transaction[2] = nominal_part
                if saldo_part:
                    current_transaction[3] = saldo_part
        #print('current_transaction : ', current_transaction)
        #print('len final_logical_rows : ', len(final_logical_rows))

    df = pd.DataFrame(final_logical_rows, columns=['tanggal transaksi', 'uraian transaksi', 'nominal', 'saldo'])
    return df