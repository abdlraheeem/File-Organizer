#Creating a File_Organizer

import os  # For interacting with the operating system (paths, folders, files)
import shutil  # For moving and copying files
import tkinter as tk  # The base Tkinter GUI library
from tkinter import filedialog, messagebox, scrolledtext, ttk  # GUI widgets: file dialogs, alerts, text areas, combo boxes
import sys  # To access script arguments and executable path

# The following libraries are used to create a shortcut in the Windows Startup folder
import pythoncom  # Needed to initialize COM libraries used by win32com
import win32com.client  # Used to create Windows shortcuts (.lnk files) via the Windows Script Host

class FileOrganizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer")
        self.root.geometry("700x600")

        self.folders = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tif'],
            'Documents': ['.pdf', '.docx', '.doc', '.xlsx', '.pptx', '.txt', '.md'],
            'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.wmv'],
            'Audio': ['.mp3', '.wav', '.flac', '.aac'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz'],
            'Others': []
        }

        self.source_folder = ''
        self.destination_folder = ''

        self.create_widgets()

    def create_widgets(self):
        # ---- Folder Selection ----
        tk.Label(self.root, text="Source Folder (e.g. Downloads):").pack(pady=3)
        self.src_entry = tk.Entry(self.root, width=70)
        self.src_entry.pack()
        tk.Button(self.root, text="Browse", command=self.browse_source).pack(pady=2)

        tk.Label(self.root, text="Destination Folder (e.g. D:/Organized):").pack(pady=3)
        self.dest_entry = tk.Entry(self.root, width=70)
        self.dest_entry.pack()
        tk.Button(self.root, text="Browse", command=self.browse_destination).pack(pady=2)

        # ---- Action Buttons ----
        tk.Button(self.root, text="Create Category Folders", command=self.create_directories).pack(pady=6)
        tk.Button(self.root, text="Organize Files", command=self.organize_files).pack(pady=6)
        tk.Button(self.root, text="Enable Auto-Start on Boot", command=self.enable_autostart).pack(pady=6)

        # ---- Log Output ----
        tk.Label(self.root, text="Log:").pack()
        self.log = scrolledtext.ScrolledText(self.root, height=10, width=85)
        self.log.pack(padx=10, pady=5)

        # ---- Category Editor ----
        tk.Label(self.root, text="Edit File Categories:").pack(pady=4)
        frame = tk.Frame(self.root)
        frame.pack()

        self.category_var = tk.StringVar()
        self.category_dropdown = ttk.Combobox(frame, textvariable=self.category_var, values=list(self.folders.keys()))
        self.category_dropdown.set("Images")
        self.category_dropdown.grid(row=0, column=0, padx=5)

        self.ext_entry = tk.Entry(frame, width=10)
        self.ext_entry.grid(row=0, column=1, padx=5)

        tk.Button(frame, text="Add Extension", command=self.add_extension).grid(row=0, column=2, padx=5)
        tk.Button(frame, text="Remove Extension", command=self.remove_extension).grid(row=0, column=3, padx=5)

        self.ext_display = scrolledtext.ScrolledText(self.root, height=5, width=85)
        self.ext_display.pack(pady=5)
        self.update_extension_display()

    # ---- Folder Browsers ----
    def browse_source(self):
        self.source_folder = filedialog.askdirectory()
        self.src_entry.delete(0, tk.END)
        self.src_entry.insert(0, self.source_folder)

    def browse_destination(self):
        self.destination_folder = filedialog.askdirectory()
        self.dest_entry.delete(0, tk.END)
        self.dest_entry.insert(0, self.destination_folder)

    # ---- Directory and File Organizing ----
    def create_directories(self):
        if not self.destination_folder:
            messagebox.showerror("Error", "Please select a destination folder.")
            return

        for folder in self.folders:
            folder_path = os.path.join(self.destination_folder, folder)
            os.makedirs(folder_path, exist_ok=True)
            self.log.insert(tk.END, f"Created (or exists): {folder_path}\n")

    def organize_files(self):
        if not self.source_folder or not self.destination_folder:
            messagebox.showerror("Error", "Please select both source and destination folders.")
            return

        files_moved = 0
        for filename in os.listdir(self.source_folder):
            file_path = os.path.join(self.source_folder, filename)
            if os.path.isfile(file_path):
                ext = os.path.splitext(filename)[1].lower()
                target_folder = 'Others'
                for folder, extensions in self.folders.items():
                    if ext in extensions:
                        target_folder = folder
                        break

                target_path = os.path.join(self.destination_folder, target_folder)
                final_path = os.path.join(target_path, filename)

                count = 1
                base, ext = os.path.splitext(filename)
                while os.path.exists(final_path):
                    final_path = os.path.join(target_path, f"{base} ({count}){ext}")
                    count += 1

                shutil.move(file_path, final_path)
                self.log.insert(tk.END, f"Moved: {filename} → {target_folder}\n")
                files_moved += 1

        self.log.insert(tk.END, f"\n✅ Done. Moved {files_moved} file(s).\n")

    # ---- Category Editor ----
    def add_extension(self):
        category = self.category_var.get()
        new_ext = self.ext_entry.get().lower().strip()
        if not new_ext.startswith("."):
            new_ext = "." + new_ext

        if new_ext and new_ext not in self.folders[category]:
            self.folders[category].append(new_ext)
            self.log.insert(tk.END, f"Added extension {new_ext} to {category}\n")
            self.update_extension_display()
        else:
            self.log.insert(tk.END, f"Extension {new_ext} already exists in {category} or is invalid.\n")

    def remove_extension(self):
        category = self.category_var.get()
        ext_to_remove = self.ext_entry.get().lower().strip()
        if not ext_to_remove.startswith("."):
            ext_to_remove = "." + ext_to_remove

        if ext_to_remove in self.folders[category]:
            self.folders[category].remove(ext_to_remove)
            self.log.insert(tk.END, f"Removed extension {ext_to_remove} from {category}\n")
            self.update_extension_display()
        else:
            self.log.insert(tk.END, f"Extension {ext_to_remove} not found in {category}\n")

    def update_extension_display(self):
        self.ext_display.delete('1.0', tk.END)
        for folder, extensions in self.folders.items():
            self.ext_display.insert(tk.END, f"{folder}: {', '.join(extensions)}\n")

    # ---- Auto Start on Boot ----
    def enable_autostart(self):
        script_path = sys.argv[0]
        if script_path.endswith(".py"):
            messagebox.showwarning("Warning", "Convert this script to EXE first to enable auto-start.")
            return

        startup_folder = os.path.join(os.getenv("APPDATA"), "Microsoft", "Windows", "Start Menu", "Programs", "Startup")
        shortcut_path = os.path.join(startup_folder, "FileOrganizer.lnk")

        pythoncom.CoInitialize()
        shell = win32com.client.Dispatch("WScript.Shell")
        shortcut = shell.CreateShortCut(shortcut_path)
        shortcut.TargetPath = script_path
        shortcut.WorkingDirectory = os.path.dirname(script_path)
        shortcut.IconLocation = script_path
        shortcut.save()

        self.log.insert(tk.END, f"✅ Auto-start enabled. Shortcut added to Startup folder.\n")


# ---------------- Run GUI --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = FileOrganizerApp(root)
    root.mainloop()
# ---------------- End of File Organizer --------------------