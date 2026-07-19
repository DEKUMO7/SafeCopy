from tkinter import *
from tkinter import filedialog, messagebox
import os
import shutil

documents = os.path.join(os.path.expanduser("~"), "Documents")
COPY_FOLDER = os.path.join(documents, "SafeCopy Files")
os.makedirs(COPY_FOLDER, exist_ok=True)

def choose_file():
    file_path = filedialog.askopenfilename(
        title="Choose Any File",
        filetypes=[("All Files", "*.*")]
    )

    if not file_path:
        return

    filename = os.path.basename(file_path)
    name, ext = os.path.splitext(filename)

    count = 2
    new_file = os.path.join(COPY_FOLDER, f"{name} ({count}){ext}")

    while os.path.exists(new_file):
        count += 1
        new_file = os.path.join(COPY_FOLDER, f"{name} ({count}){ext}")

    shutil.copy2(file_path, new_file)

    # Open the copied file
    os.startfile(new_file)

    status.config(text=f"✅ Opened: {os.path.basename(new_file)}")

def open_folder():
    os.startfile(COPY_FOLDER)

root = Tk()
root.title("SafeCopy")
root.geometry("420x250")
root.resizable(False, False)


Label(
    root,
    text="🛡 SafeCopy",
    font=("Arial", 20, "bold")
).pack(pady=15)

Button(
    root,
    text="📂 Choose File",
    font=("Arial", 12),
    width=22,
    command=choose_file
).pack(pady=10)

Button(
    root,
    text="📁 Open Copy Folder",
    font=("Arial", 12),
    width=22,
    command=open_folder
).pack(pady=10)

status = Label(
    root,
    text="Choose a file to create a safe copy.",
    fg="blue",
    wraplength=380
)
status.pack(pady=20)

root.mainloop()