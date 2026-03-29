import tkinter as tk
from tkinter import filedialog, ttk  # ttk has the modern Combobox


def start_processing():
    bank = bank_selection.get()
    file = label_status.cget("text")

    if "Selected:" in file and bank != "Select Bank":
        print(f"Processing {bank} statement: {file}")
        # Here is where you will call your parser.py logic later!
    else:
        label_status.config(text="Error: Pick a bank AND a file!", fg="red")


root = tk.Tk()
root.title("Finance Tracker ETL")
root.geometry("400x300")

# 1. Dropdown (Combobox)
tk.Label(root, text="Step 1: Select Data Source").pack(pady=5)
bank_options = ["BCA", "Mandiri", "BNI", "BPS Cash (WhatsApp)"]
bank_selection = ttk.Combobox(root, values=bank_options, state="readonly")
bank_selection.set("Select Bank")  # Default value
bank_selection.pack(pady=10)

# 2. File Picker Button (From our previous step)
tk.Label(root, text="Step 2: Upload File").pack(pady=5)
btn_browse = tk.Button(root, text="Browse PDF",
                       command=lambda: label_status.config(text=f"Selected: {filedialog.askopenfilename()}"))
btn_browse.pack()

label_status = tk.Label(root, text="No file selected", fg="grey")
label_status.pack(pady=5)

# 3. The "Process" Button
btn_run = tk.Button(root, text="Run ETL Pipeline", command=start_processing, bg="green", fg="white")
btn_run.pack(pady=20)

root.mainloop()