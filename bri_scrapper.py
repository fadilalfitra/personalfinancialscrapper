import pdfplumber
import pandas as pd

def scrape_bri_exact_table(pdf_path):
    all_rows = []

    # Define the headers exactly as shown in your image
    columns = [
        "Tanggal Transaksi", "waktu","Uraian Transaksi", "Teller",
        "Debet", "Kredit", "Saldo"
    ]

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            print(f"Processing Page {i+1}/{len(pdf.pages)}")
            # We use 'text' strategy but force it to look for the specific headers
            # to identify where the table data starts.
            table = page.extract_table({
                "vertical_strategy": "text",
                "horizontal_strategy": "lines", # Targeted for financial docs
                "intersection_y_tolerance": 10,
            })

            if not table:
                print(f"  No table found on Page {i+1}")
                continue

            print(f"  Table found on Page {i+1}, first few rows: {table[:5]}")

            for row in table:
                # 1. Basic Cleaning: Remove newlines and extra spaces
                clean_row = [str(cell).replace('\n', ' ').strip() if cell else "" for cell in row]

                # 2. Skip Header Rows or Summary Rows
                # These strings are pulled directly from your uploaded file [cite: 13, 22, 31]
                if "Tanggal Transaksi" in clean_row or "Saldo Awal" in clean_row or not clean_row[0]:
                    continue

                # 3. Structural Check: Ensure the row can provide all 7 columns
                # Based on the inspection of `table` variable, the relevant data is at specific indices.
                if len(clean_row) >= 10: # Handles Page 3 structure
                    # Manually select the elements corresponding to the 7 defined columns
                    extracted_data = [
                        clean_row[0], # "Tanggal Transaksi"
                        clean_row[1], # "waktu"
                        clean_row[2], # "Uraian Transaksi"
                        clean_row[4], # "Teller" (index 3 was empty)
                        clean_row[6], # "Debet" (index 5 was empty)
                        clean_row[7], # "Kredit"
                        clean_row[9]  # "Saldo" (index 8 was empty)
                    ]
                    all_rows.append(extracted_data)
                elif len(clean_row) == 6: # Handles Page 2 structure
                    # Split the first element into date and time
                    datetime_str = clean_row[0].split(' ', 1)
                    date = datetime_str[0] if len(datetime_str) > 0 else ""
                    time = datetime_str[1] if len(datetime_str) > 1 else ""

                    extracted_data = [
                        date,                     # "Tanggal Transaksi"
                        time,                     # "waktu"
                        clean_row[1],             # "Uraian Transaksi"
                        clean_row[2],             # "Teller"
                        clean_row[3],             # "Debet"
                        clean_row[4],             # "Kredit"
                        clean_row[5]              # "Saldo"
                    ]
                    all_rows.append(extracted_data)
                elif len(clean_row) == 8: # Handles Page 1 transaction rows
                    # Manually select the elements corresponding to the 7 defined columns
                    # Assuming clean_row[5] is noise and Saldo is implicitly missing for these rows
                    extracted_data = [
                        clean_row[0],                     # "Tanggal Transaksi"
                        clean_row[1],                     # "waktu"
                        f"{clean_row[2]} {clean_row[3]}", # "Uraian Transaksi" (concatenated)
                        clean_row[4],                     # "Teller"
                        clean_row[6],                     # "Debet" (skipping clean_row[5])
                        clean_row[7],                     # "Kredit"
                        ""                                # "Saldo" (missing in this structure)
                    ]
                    all_rows.append(extracted_data)

    # Create the DataFrame
    df = pd.DataFrame(all_rows, columns=columns)

    # 4. Filter out any remaining noise (like page footers or initial non-transactional rows) [cite: 14, 23]
    df = df[df['Tanggal Transaksi'].str.contains(r'\d{2}/\d{2}/\d{2}', na=False)]

    return df