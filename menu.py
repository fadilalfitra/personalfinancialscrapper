import tkinter as tk
from tkinter import filedialog
import os


def select_file():
    # This opens the standard "Open File" window
    file_path = filedialog.askopenfilename(
        title="Select Bank E-Statement",
        filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
    )

    if file_path:
        filename = os.path.basename(file_path)
        label_status.config(text=f"Selected: {filename}", fg="green")
        return file_path
    else:
        label_status.config(text="No file selected", fg="red")
        return None


# 1. Create the Main Window
root = tk.Tk()
root.title("Indonesian Finance Tracker - ETL")
root.geometry("400x200")

# 2. Add a Label (Instruction)
label_instr = tk.Label(root, text="Upload your Bank E-Statement (PDF)", pady=20)
label_instr.pack()

# 3. Add the Upload Button
btn_upload = tk.Button(root, text="Browse Files", command=select_file, width=20)
btn_upload.pack()

# 4. Status Label (To show which file was picked)
label_status = tk.Label(root, text="Waiting for file...", pady=20)
label_status.pack()

# Start the GUI
root.mainloop()