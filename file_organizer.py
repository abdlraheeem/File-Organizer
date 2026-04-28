#Smart File Organizer GUI Application
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, PhotoImage
import os
import shutil
from pathlib import Path

class FileOrganizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart File Organizer")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f0f0')

        # Variables
        self.source_folder = tk.StringVar()
        self.dest_folder = tk.StringVar()
        self.include_subfolders = tk.BooleanVar(value=True)

        # Initialize logo_image here, but don't load the PhotoImage yet
        self.logo_image = None # Or you can remove this line and just initialize in setup_ui

        # File type variables (rest of your file_types and folder_names dictionaries)
        # ...
        self.file_types = {
            '3D Files': tk.BooleanVar(value=True),
            'Audio Files': tk.BooleanVar(value=True),
            'Backup Files': tk.BooleanVar(value=True),
            'CAD Files': tk.BooleanVar(value=True),
            'Compressed Files': tk.BooleanVar(value=True),
            'Development Files': tk.BooleanVar(value=True),
            'Disk Image Files': tk.BooleanVar(value=True),
            'Document Files': tk.BooleanVar(value=True),
            'Ebook Files': tk.BooleanVar(value=True),
            'Font Files': tk.BooleanVar(value=True),
            'Image Files': tk.BooleanVar(value=True),
            'Program Files': tk.BooleanVar(value=True),
            'Spreadsheet Files': tk.BooleanVar(value=True),
            'Vector Files': tk.BooleanVar(value=True),
            'Video Files': tk.BooleanVar(value=True),
            'Unknown Files': tk.BooleanVar(value=True)
        }

        self.folder_names = {
            '3D Files': '3D Files',
            'Audio Files': 'Audio',
            'Backup Files': 'Backups',
            'CAD Files': 'CAD',
            'Compressed Files': 'Compressed',
            'Development Files': 'Development',
            'Disk Image Files': 'Disk Images',
            'Document Files': 'Documents',
            'Ebook Files': 'Ebooks',
            'Font Files': 'Fonts',
            'Image Files': 'Images',
            'Program Files': 'Programs',
            'Spreadsheet Files': 'Spreadsheets',
            'Vector Files': 'Vectors',
            'Video Files': 'Videos',
            'Unknown Files': 'Other'
        }
        self.setup_ui()
        
    def setup_ui(self):
        # Header with icon and title
        header_frame = tk.Frame(self.root, bg='#f0f0f0', height=60) # This height should now be sufficient
        header_frame.pack(fill='x', padx=10, pady=5)
        header_frame.pack_propagate(False)

        # Load the pre-sized image
        try:
            # Assumes Logo.png is now 48x48 or 50x50 pixels
            self.logo_image = PhotoImage(file="D:/RAM/PF Project/Logo.png", master=self.root)
            icon_label = tk.Label(header_frame, image=self.logo_image, bg='#f0f0f0')
            icon_label.pack(side='left', padx=(10, 5))
        except FileNotFoundError:
            messagebox.showerror("Image Error", "Logo.png not found. Please ensure it's in the same directory.")
            icon_label = tk.Label(header_frame, text="📁", font=('Arial', 24), bg='#f0f0f0')
            icon_label.pack(side='left', padx=(10, 5))
        except tk.TclError:
            # Handle other image loading errors (e.g., corrupted file, wrong format)
            messagebox.showerror("Image Error", "Could not load Logo.png. Is it a valid image file?")
            icon_label = tk.Label(header_frame, text="📁", font=('Arial', 24), bg='#f0f0f0')
            icon_label.pack(side='left', padx=(10, 5))

        title_label = tk.Label(header_frame, text=" Smart File Organizer",
                              font=('Arial', 14, 'bold'), bg='#f0f0f0')
        title_label.pack(side='left', padx=5)

        # ... rest of your setup_ui method ...
        
        # Step 1: Select Source Folder
        self.create_step_frame("STEP 1: SELECT SOURCE FOLDER", self.create_source_section)
        
        # Step 2: Select Destination Folder
        self.create_step_frame("STEP 2: SELECT DESTINATION FOLDER", self.create_dest_section)
        
        # Step 3: Clean Up Options
        self.create_step_frame("STEP 3: CLEAN UP OPTIONS", self.create_options_section)
        
        # Start button - Big and eye-catching
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=30)
        
        start_btn = tk.Button(button_frame, text="START ORGANIZING", 
                             bg="#2B8EF8", fg='white',  # Sea green color
                             font=('Arial', 16, 'bold'), 
                             padx=40, pady=15,
                             relief='raised', bd=3,
                             activebackground="#2279D6",  # Darker green when clicked
                             activeforeground='white',
                             cursor='hand2',
                             command=self.start_organizing)
        start_btn.pack()
        
        # Add hover effect
        def on_enter(e):
            start_btn.config(bg="#39A2ED")  # Lime green on hover

        def on_leave(e):
            start_btn.config(bg='#2279D6')  # Back to sea green
            
        start_btn.bind("<Enter>", on_enter)
        start_btn.bind("<Leave>", on_leave)
        
    def create_step_frame(self, title, content_func):
        # Blue header
        header = tk.Frame(self.root, bg="#2279D6", height=30)
        header.pack(fill='x', padx=10, pady=(10, 0))
        header.pack_propagate(False)

        title_label = tk.Label(header, text=title, bg='#2279D6', fg='white',
                              font=('Arial', 9, 'bold'))
        title_label.pack(side='left', padx=10, pady=5)
        
        # Content frame
        content_frame = tk.Frame(self.root, bg='white', relief='solid', bd=1)
        content_frame.pack(fill='x', padx=10, pady=(0, 5))
        
        content_func(content_frame)
        
    def create_source_section(self, parent):
        frame = tk.Frame(parent, bg='white')
        frame.pack(fill='x', padx=15, pady=15)
        
        # Folder icon and path
        folder_frame = tk.Frame(frame, bg='white')
        folder_frame.pack(fill='x')
        
        folder_icon = tk.Label(folder_frame, text="📁", font=('Arial', 20), bg='white')
        folder_icon.pack(side='left', padx=(0, 10))
        
        path_frame = tk.Frame(folder_frame, bg='white')
        path_frame.pack(side='left', fill='x', expand=True)
        
        path_label = tk.Label(path_frame, text="C:\\Test", bg='white', font=('Arial', 10))
        path_label.pack(anchor='w')
        
        choose_btn = tk.Button(path_frame, text="CHOOSE...", bg='#e0e0e0',
                              font=('Arial', 8), command=self.choose_source_folder)
        choose_btn.pack(anchor='w', pady=(5, 0))
        
        # Note
        note_label = tk.Label(frame, text="Note: This is your dirty folder. Once the process is complete, your files will be\nneatly organized!", 
                             bg='white', font=('Arial', 8), fg='gray', justify='left')
        note_label.pack(anchor='w', pady=(10, 0))
        
    def create_dest_section(self, parent):
        frame = tk.Frame(parent, bg='white')
        frame.pack(fill='x', padx=15, pady=15)
        
        # Folder icon and path
        folder_frame = tk.Frame(frame, bg='white')
        folder_frame.pack(fill='x')
        
        folder_icon = tk.Label(folder_frame, text="📂", font=('Arial', 20), bg='white')
        folder_icon.pack(side='left', padx=(0, 10))
        
        path_frame = tk.Frame(folder_frame, bg='white')
        path_frame.pack(side='left', fill='x', expand=True)
        
        path_label = tk.Label(path_frame, text="C:\\Test", bg='white', font=('Arial', 10))
        path_label.pack(anchor='w')
        
        choose_btn = tk.Button(path_frame, text="CHOOSE...", bg='#e0e0e0',
                              font=('Arial', 8), command=self.choose_dest_folder)
        choose_btn.pack(anchor='w', pady=(5, 0))
        
        # Note
        note_label = tk.Label(frame, text="Note: This is your destination folder. All your files will be organized and moved to\nthis folder.", 
                             bg='white', font=('Arial', 8), fg='gray', justify='left')
        note_label.pack(anchor='w', pady=(10, 0))
        
    def create_options_section(self, parent):
        frame = tk.Frame(parent, bg='white')
        frame.pack(fill='x', padx=15, pady=15)
        
        # Options icon and checkbox
        options_frame = tk.Frame(frame, bg='white')
        options_frame.pack(fill='x')
        
        options_icon = tk.Label(options_frame, text="⚙️", font=('Arial', 20), bg='white')
        options_icon.pack(side='left', padx=(0, 10))
        
        checkbox_frame = tk.Frame(options_frame, bg='white')
        checkbox_frame.pack(side='left', fill='x', expand=True)
        
        subfolder_cb = tk.Checkbutton(checkbox_frame, text="Include files inside subfolders",
                                     variable=self.include_subfolders, bg='white',
                                     font=('Arial', 10))
        subfolder_cb.pack(anchor='w')
        
        more_options_btn = tk.Button(checkbox_frame, text="MORE OPTIONS",
                                   bg='#e0e0e0', font=('Arial', 8),
                                   command=self.show_organizing_rules)
        more_options_btn.pack(anchor='w', pady=(5, 0))
        
    def show_organizing_rules(self):
        # Create organizing rules window
        rules_window = tk.Toplevel(self.root)
        rules_window.title("Organizing Rules")
        rules_window.geometry("400x600")
        rules_window.configure(bg='#f0f0f0')
        rules_window.transient(self.root)
        rules_window.grab_set()
        
        # Header
        header = tk.Frame(rules_window, bg='#4a90e2', height=30)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        title_label = tk.Label(header, text="ORGANIZING RULES", bg='#4a90e2', fg='white',
                              font=('Arial', 9, 'bold'))
        title_label.pack(side='left', padx=10, pady=5)
        
        # Content
        content_frame = tk.Frame(rules_window, bg='white', relief='solid', bd=1)
        content_frame.pack(fill='both', expand=True, padx=10, pady=(0, 10))
        
        # Icon and title
        top_frame = tk.Frame(content_frame, bg='white')
        top_frame.pack(fill='x', padx=15, pady=10)
        
        folder_icon = tk.Label(top_frame, text="📁", font=('Arial', 20), bg='white')
        folder_icon.pack(side='left', padx=(0, 10))
        
        customize_label = tk.Label(top_frame, text="Customize Organizing Rules",
                                  bg='white', font=('Arial', 10, 'bold'))
        customize_label.pack(side='left')
        
        # Note
        note_label = tk.Label(content_frame, 
                             text="Note: You can customize the folder names that your files will be organized into.\nFolder names do not support special characters.",
                             bg='white', font=('Arial', 8), fg='gray', justify='left')
        note_label.pack(padx=15, pady=(0, 10), anchor='w')
        
        # Headers
        header_frame = tk.Frame(content_frame, bg='white')
        header_frame.pack(fill='x', padx=15, pady=(0, 5))
        
        enabled_label = tk.Label(header_frame, text="Enabled", bg='white', font=('Arial', 9, 'bold'))
        enabled_label.pack(side='left', padx=(0, 80))
        
        folder_name_label = tk.Label(header_frame, text="Folder Name", bg='white', font=('Arial', 9, 'bold'))
        folder_name_label.pack(side='left')
        
        # Scrollable frame for file types
        canvas = tk.Canvas(content_frame, bg='white')
        scrollbar = ttk.Scrollbar(content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # File type checkboxes and entries
        self.folder_entries = {}
        for file_type in self.file_types:
            row_frame = tk.Frame(scrollable_frame, bg='white')
            row_frame.pack(fill='x', padx=15, pady=2)
            
            cb = tk.Checkbutton(row_frame, variable=self.file_types[file_type], bg='white')
            cb.pack(side='left', padx=(0, 20))
            
            type_label = tk.Label(row_frame, text=file_type, bg='white', font=('Arial', 9), width=15, anchor='w')
            type_label.pack(side='left', padx=(0, 10))
            
            entry_var = tk.StringVar(value=self.folder_names[file_type])
            entry = tk.Entry(row_frame, textvariable=entry_var, font=('Arial', 9), width=15)
            entry.pack(side='left')
            self.folder_entries[file_type] = entry_var
        
        canvas.pack(side="left", fill="both", expand=True, padx=(15, 0))
        scrollbar.pack(side="right", fill="y", padx=(0, 15))
        
        # Note about unchecked files
        bottom_note = tk.Label(content_frame, text="Note: Unchecked file types will not be moved/organized.",
                              bg='white', font=('Arial', 8), fg='gray')
        bottom_note.pack(padx=15, pady=10, anchor='w')
        
        # Buttons
        button_frame = tk.Frame(rules_window, bg='#f0f0f0')
        button_frame.pack(fill='x', padx=10, pady=10)
        
        ok_btn = tk.Button(button_frame, text="OK", bg='#e0e0e0', padx=20, pady=5,
                          command=lambda: self.save_rules(rules_window))
        ok_btn.pack(side='left', padx=(0, 10))
        
        defaults_btn = tk.Button(button_frame, text="DEFAULTS", bg='#e0e0e0', padx=20, pady=5,
                               command=self.restore_defaults)
        defaults_btn.pack(side='left')
        
    def save_rules(self, window):
        # Update folder names from entries
        for file_type, entry_var in self.folder_entries.items():
            self.folder_names[file_type] = entry_var.get()
        window.destroy()
        
    def restore_defaults(self):
        defaults = {
            '3D Files': '3D Files',
            'Audio Files': 'Audio',
            'Backup Files': 'Backups',
            'CAD Files': 'CAD',
            'Compressed Files': 'Compressed',
            'Development Files': 'Development',
            'Disk Image Files': 'Disk Images',
            'Document Files': 'Documents',
            'Ebook Files': 'Ebooks',
            'Font Files': 'Fonts',
            'Image Files': 'Images',
            'Program Files': 'Programs',
            'Spreadsheet Files': 'Spreadsheets',
            'Vector Files': 'Vectors',
            'Video Files': 'Videos',
            'Unknown Files': 'Other'
        }
        
        for file_type, entry_var in self.folder_entries.items():
            entry_var.set(defaults[file_type])
            self.folder_names[file_type] = defaults[file_type]
        
    def choose_source_folder(self):
        folder = filedialog.askdirectory(title="Select Source Folder")
        if folder:
            self.source_folder.set(folder)
            
    def choose_dest_folder(self):
        folder = filedialog.askdirectory(title="Select Destination Folder")
        if folder:
            self.dest_folder.set(folder)
            
    def get_file_category(self, file_extension):
        """Determine file category based on extension"""
        ext = file_extension.lower()
        
        image_exts = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg'}
        video_exts = {'.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm', '.m4v'}
        audio_exts = {'.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'}
        document_exts = {'.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt'}
        spreadsheet_exts = {'.xls', '.xlsx', '.csv', '.ods'}
        compressed_exts = {'.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'}
        development_exts = {'.py', '.js', '.html', '.css', '.cpp', '.java', '.c', '.php'}
        
        if ext in image_exts:
            return 'Image Files'
        elif ext in video_exts:
            return 'Video Files'
        elif ext in audio_exts:
            return 'Audio Files'
        elif ext in document_exts:
            return 'Document Files'
        elif ext in spreadsheet_exts:
            return 'Spreadsheet Files'
        elif ext in compressed_exts:
            return 'Compressed Files'
        elif ext in development_exts:
            return 'Development Files'
        else:
            return 'Unknown Files'
    
    def start_organizing(self):
        if not self.source_folder.get():
            messagebox.showerror("Error", "Please select a source folder")
            return
            
        if not self.dest_folder.get():
            messagebox.showerror("Error", "Please select a destination folder")
            return
            
        try:
            self.organize_files()
            messagebox.showinfo("Success", "Files organized successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def organize_files(self):
        source = Path(self.source_folder.get())
        dest = Path(self.dest_folder.get())
        
        # Get all files from source
        if self.include_subfolders.get():
            files = source.rglob('*')
        else:
            files = source.glob('*')
            
        files = [f for f in files if f.is_file()]
        
        # Organize files
        for file_path in files:
            category = self.get_file_category(file_path.suffix)
            
            # Check if this category is enabled
            if not self.file_types[category].get():
                continue
                
            # Create destination folder
            dest_folder = dest / self.folder_names[category]
            dest_folder.mkdir(parents=True, exist_ok=True)
            
            # Move file
            dest_file = dest_folder / file_path.name
            counter = 1
            while dest_file.exists():
                name = file_path.stem + f"_{counter}" + file_path.suffix
                dest_file = dest_folder / name
                counter += 1
                
            shutil.move(str(file_path), str(dest_file))

def main():
    root = tk.Tk()
    app = FileOrganizerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

