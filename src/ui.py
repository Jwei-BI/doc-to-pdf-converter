import tkinter as tk
from tkinter import Tk, Label, Frame, filedialog, messagebox
from tkinter import ttk
import os
import datetime
from utils import list_doc_files
from converter import *
import sys

class DocToPdfConverterUI:
    def __init__(self, master):
        self.master = master
        master.title("DOC to PDF Converter - Jwei Ma")
        # Compute absolute path for logo.ico
        if hasattr(sys, '_MEIPASS'):
            base_path = sys._MEIPASS
        else:
            base_path = os.path.abspath(".")
        icon_path = os.path.join(base_path, "logo.ico")
        try:
            master.iconbitmap(icon_path)
        except Exception as e:
            print(f"Failed to set icon: {e}")
            
        master.geometry("800x600")
        master.minsize(600, 400)
        
        # Set overall background color for root
        master.configure(bg="#f8faff")
        
        # Set up a modern theme and custom styles with a complementary color scheme
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f8faff")
        style.configure("TLabel", background="#f8faff", font=("Segoe UI", 10))
        style.configure("TEntry", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10), padding=6,
                        background="#4da6ff", foreground="#ffffff")
        style.map("TButton", background=[("active", "#3399ff")])
        # Update progress bar style for a popular color scheme:
        style.configure("TProgressbar",
                        troughcolor="#d9d9d9",
                        background="#4da6ff",
                        thickness=10)
        
        # Initialize task counter
        self.task_count = 0
        
        master.grid_rowconfigure(0, weight=1)
        master.grid_columnconfigure(0, weight=1)
        
        # Main container with grid layout
        self.main_frame = Frame(master, padx=20, pady=20, bg="#f8faff")
        self.main_frame.grid(row=0, column=0, sticky="nsew")
        for col in range(3):
            self.main_frame.grid_columnconfigure(col, weight=1)
        self.main_frame.grid_rowconfigure(5, weight=1)  # Adjust row index for log widget
        
        # Logo display (ensure logo.png is in the proper location)
        # try:
        #     self.logo_img = tk.PhotoImage(file="logo.png")
        #     Label(self.main_frame, image=self.logo_img, bg="#f8faff")\
        #         .grid(row=0, column=0, columnspan=3, pady=(0,10))
        # except Exception as e:
        #     print(f"Logo not loaded: {e}")
        
        # Input directory selection
        Label(self.main_frame, text="Select Input Directory:", bg="#f8faff")\
            .grid(row=1, column=0, sticky="ew", pady=(0,5))
        self.input_entry = tk.Entry(self.main_frame, width=50, font=("Segoe UI", 10))
        self.input_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=(0,5))
        ttk.Button(self.main_frame, text="Browse", command=self.select_input_directory, style="TButton")\
            .grid(row=1, column=2, sticky="ew", padx=5, pady=(0,5))
        
        # Output directory selection
        Label(self.main_frame, text="Select Output Directory:", bg="#f8faff")\
            .grid(row=2, column=0, sticky="ew", pady=5)
        self.output_entry = tk.Entry(self.main_frame, width=50, font=("Segoe UI", 10))
        self.output_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)
        ttk.Button(self.main_frame, text="Browse", command=self.select_output_directory, style="TButton")\
            .grid(row=2, column=2, sticky="ew", padx=5, pady=5)
        
        # Convert button (centered)
        ttk.Button(self.main_frame, text="Convert", command=self.convert_docs, style="TButton")\
            .grid(row=3, column=0, columnspan=3, pady=15)
        
        # Progress bar
        self.progressbar = ttk.Progressbar(self.main_frame, mode='determinate', style="TProgressbar")
        self.progressbar.grid(row=4, column=0, columnspan=3, sticky="ew", pady=10)
        
        # Log output text widget with scrollbar
        self.log_text = tk.Text(self.main_frame, height=12, width=70, font=("Segoe UI", 10))
        self.log_text.grid(row=5, column=0, columnspan=3, sticky="nsew", pady=10)
        scrollbar = tk.Scrollbar(self.main_frame, command=self.log_text.yview)
        scrollbar.grid(row=5, column=3, sticky='ns', pady=10)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.input_dir = None
        self.output_dir = None
        self.last_input = None
        self.last_output = None
    
    def log(self, message):
        self.log_text.config(state="normal")
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.log_text.insert(tk.END, f"{timestamp} - {message}\n")
        self.log_text.see(tk.END)
        self.log_text.config(state="disabled")
    
    def select_input_directory(self):
        self.input_dir = filedialog.askdirectory()
        if self.input_dir:
            self.input_entry.delete(0, tk.END)
            self.input_entry.insert(0, self.input_dir)
            self.log(f"Selected input directory: {self.input_dir}")
        else:
            messagebox.showwarning("Warning", "No directory selected.")
            self.log("Input directory selection cancelled.")
    
    def select_output_directory(self):
        self.output_dir = filedialog.askdirectory()
        if self.output_dir:
            self.output_entry.delete(0, tk.END)
            self.output_entry.insert(0, self.output_dir)
            self.log(f"Selected output directory: {self.output_dir}")
        else:
            messagebox.showwarning("Warning", "No directory selected.")
            self.log("Output directory selection cancelled.")
    
    def convert_docs(self):
        if not self.input_dir or not os.path.isdir(self.input_dir):
            messagebox.showwarning("Warning", "Input path is not a valid directory.")
            self.log("Invalid input directory.")
            return
        if not self.output_dir or not os.path.isdir(self.output_dir):
            messagebox.showwarning("Warning", "Output path is not a valid directory.")
            self.log("Invalid output directory.")
            return
        
        if self.last_input == self.input_dir and self.last_output == self.output_dir:
            proceed = messagebox.askyesno("Warning", "Files in the output directory may be overwritten. Do you want to continue?")
            if not proceed:
                self.log("Conversion cancelled by user (overwriting risk).")
                return
        
        self.last_input = self.input_dir
        self.last_output = self.output_dir
        self.task_count += 1
        
        doc_files = list_doc_files(self.input_dir)
        total = len(doc_files)
        self.progressbar['maximum'] = total if total > 0 else 1
        self.progressbar['value'] = 0
        
        self.log("")
        self.log("================================================")
        self.log(f"Starting conversion task #{self.task_count}: Found {total} document file(s).")
        self.log("================================================")
        
        if not os.path.isdir(self.input_dir):
            self.log(f"{self.input_dir} is not a valid directory.")
        if not os.path.isdir(self.output_dir):
            self.log(f"{self.output_dir} is not a valid directory.")
        pythoncom.CoInitialize()
        word = get_word_application()
        word.Visible = False
        for i, doc_file in enumerate(doc_files, start=1):
            self.log("")
            self.log(f"Starting file {i}/{total}: {doc_file}")
            try:
                doc_path = os.path.join(self.input_dir, doc_file)
                pdf_path = os.path.join(self.output_dir, f"{os.path.splitext(doc_file)[0]}.pdf")
                convert_single_doc(word, doc_path, pdf_path)
                self.log(f"File {i} completed: {doc_file}")
            except Exception as e:
                self.log(f"File {i} failed: {doc_file} - {e}")
            self.progressbar['value'] = i
            self.master.update_idletasks()
            time.sleep(0.5)
        try:
            word.Quit()
        except Exception as e_quit:
            self.log(f"Failed Word.Quit: {e_quit}")
        pythoncom.CoUninitialize()

        self.log("Conversion task completed.")
        messagebox.showinfo("Info", f"Conversion task #{self.task_count} completed.")

def create_ui():
    root = Tk()
    app = DocToPdfConverterUI(root)
    root.mainloop()

if __name__ == "__main__":
    create_ui()
