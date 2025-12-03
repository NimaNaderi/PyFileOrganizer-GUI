import os
import shutil
import hashlib
import threading
import datetime
import platform
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path

APP_TITLE = "Smart Organizer Pro"
APP_VERSION = "4.0.0"
LOG_FILE = "enterprise_log.txt"

LANGUAGES = {
    "DE": {
        "tab_dash": "Dashboard",
        "tab_stats": "Analytik & Statistik",
        "tab_settings": "Erweiterte Einstellungen",
        "grp_source": "Quellverzeichnis",
        "browse": "Durchsuchen...",
        "grp_actions": "Steuerung",
        "start": "ORGANISATION STARTEN",
        "simulate": "Simulation (Dry Run)",
        "undo": "Rückgängig machen (Undo)",
        "grp_options": "Parameter",
        "msg_select_folder": "Bitte wählen Sie zuerst einen Ordner aus!",
        "opt_dup": "Duplikate entfernen (MD5-Hash)",
        "opt_date": "Nach Jahr/Monat sortieren",
        "opt_size": "Nach Dateigröße klassifizieren",
        "opt_rec": "Rekursiver Scan (Unterordner)",
        "opt_dry": "Nur Simulation (Keine Änderungen)",
        "status_ready": "System bereit.",
        "status_working": "Verarbeite: ",
        "status_done": "Vorgang abgeschlossen.",
        "menu_file": "Datei",
        "menu_exit": "Beenden",
        "menu_view": "Ansicht",
        "menu_lang": "Sprache",
        "menu_theme": "Design",
        "theme_dark": "Dark Mode",
        "theme_light": "Light Mode",
        "col_cat": "Kategorie",
        "col_count": "Dateien",
        "col_size": "Größe (MB)",
        "msg_error_path": "Ungültiger Pfad!",
        "msg_success": "Erfolgreich durchgeführt.",
        "msg_sim_end": "Simulation beendet. Bericht im Log.",
        "log_start": "Prozess gestartet...",
        "log_sim": "[SIMULATION] Wäre verschoben: "
    },
    "EN": {
        "tab_dash": "Dashboard",
        "tab_stats": "Analytics & Stats",
        "tab_settings": "Advanced Settings",
        "grp_source": "Source Directory",
        "browse": "Browse...",
        "grp_actions": "Controls",
        "start": "START ORGANIZATION",
        "msg_select_folder": "Please select a folder first!",
        "simulate": "Simulation (Dry Run)",
        "undo": "Undo Last Action",
        "grp_options": "Parameters",
        "opt_dup": "Remove Duplicates (MD5)",
        "opt_date": "Sort by Year/Month",
        "opt_size": "Classify by File Size",
        "opt_rec": "Recursive Scan (Subfolders)",
        "opt_dry": "Simulation Only (No Changes)",
        "status_ready": "System Ready.",
        "status_working": "Processing: ",
        "status_done": "Operation Completed.",
        "menu_file": "File",
        "menu_exit": "Exit",
        "menu_view": "View",
        "menu_lang": "Language",
        "menu_theme": "Theme",
        "theme_dark": "Dark Mode",
        "theme_light": "Light Mode",
        "col_cat": "Category",
        "col_count": "Files",
        "col_size": "Size (MB)",
        "msg_error_path": "Invalid Path!",
        "msg_success": "Successfully completed.",
        "msg_sim_end": "Simulation ended. Check logs.",
        "log_start": "Process started...",
        "log_sim": "[SIMULATION] Would move: "
    },
    "FA": {
        "tab_dash": "داشبورد عملیات",
        "tab_stats": "آمار و تحلیل",
        "tab_settings": "تنظیمات پیشرفته",
        "grp_source": "مسیر پوشه منبع",
        "browse": "انتخاب پوشه...",
        "msg_select_folder": "لطفاً ابتدا یک پوشه را انتخاب کنید!",
        "grp_actions": "کنترل پنل",
        "start": "شروع مرتب‌سازی",
        "simulate": "شبیه‌سازی (آزمایشی)",
        "undo": "بازگشت عملیات (Undo)",
        "grp_options": "پارامترهای اجرا",
        "opt_dup": "حذف فایل‌های تکراری (MD5)",
        "opt_date": "مرتب‌سازی بر اساس سال/ماه",
        "opt_size": "دسته‌بندی بر اساس حجم فایل",
        "opt_rec": "اسکن زیرپوشه‌ها (Recursive)",
        "opt_dry": "فقط شبیه‌سازی (بدون تغییر فایل)",
        "status_ready": "سیستم آماده است.",
        "status_working": "در حال پردازش: ",
        "status_done": "عملیات با موفقیت پایان یافت.",
        "menu_file": "پرونده",
        "menu_exit": "خروج",
        "menu_view": "نمایش",
        "menu_lang": "زبان",
        "menu_theme": "پوسته",
        "theme_dark": "تاریک",
        "theme_light": "روشن",
        "col_cat": "دسته‌بندی",
        "col_count": "تعداد فایل",
        "col_size": "حجم (مگابایت)",
        "msg_error_path": "مسیر اشتباه است!",
        "msg_success": "با موفقیت انجام شد.",
        "msg_sim_end": "شبیه‌سازی تمام شد. لاگ را چک کنید.",
        "log_start": "فرآیند آغاز شد...",
        "log_sim": "[شبیه‌سازی] جابجا می‌شد: "
    }
}

FILE_MAP = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico", ".raw", ".heic"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm", ".m4v", ".3gp", ".mpeg"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".wma", ".m4a", ".midi", ".alac"],
    "Docs": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".odt", ".rtf", ".md", ".tex"],
    "Execs": [".exe", ".msi", ".apk", ".bat", ".sh", ".jar", ".iso", ".bin", ".app", ".deb", ".rpm"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz", ".iso"],
    "Dev": [".py", ".js", ".html", ".css", ".cs", ".php", ".java", ".c", ".cpp", ".h", ".sql", ".json", ".xml", ".ts", ".go", ".rb"],
    "Design": [".psd", ".ai", ".xd", ".fig", ".sketch", ".indd", ".cdr"],
    "Fonts": [".ttf", ".otf", ".woff", ".woff2", ".eot"]
}

class ToolTip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text = text
        self.tip_window = None
        widget.bind("<Enter>", self.show_tip)
        widget.bind("<Leave>", self.hide_tip)

    def show_tip(self, event=None):
        x, y, _, _ = self.widget.bbox("insert")
        x += self.widget.winfo_rootx() + 25
        y += self.widget.winfo_rooty() + 25
        self.tip_window = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        label = tk.Label(tw, text=self.text, justify=tk.LEFT,
                         background="#ffffe0", relief=tk.SOLID, borderwidth=1,
                         font=("tahoma", "8", "normal"))
        label.pack(ipadx=1)

    def hide_tip(self, event=None):
        if self.tip_window:
            self.tip_window.destroy()
            self.tip_window = None

class EnterpriseLogger:
    def __init__(self, text_widget, progress_var, status_var):
        self.widget = text_widget
        self.progress = progress_var
        self.status = status_var
        self.lock = threading.Lock()

    def write(self, message, level="INFO"):
        with self.lock:
            ts = datetime.datetime.now().strftime("%H:%M:%S")
            full_msg = f"[{ts}] [{level}] {message}\n"
            
            self.widget.config(state=tk.NORMAL)
            
            tag = "normal"
            if level == "ERROR": tag = "error"
            elif level == "SUCCESS": tag = "success"
            elif level == "SIM": tag = "sim"
            
            self.widget.insert(tk.END, full_msg, tag)
            self.widget.see(tk.END)
            self.widget.config(state=tk.DISABLED)
            
            with open(LOG_FILE, "a", encoding="utf-8") as f:
                f.write(full_msg)

    def set_status(self, text):
        self.status.set(text)

    def set_progress(self, value):
        self.progress.set(value)

class AnalysisEngine:
    def __init__(self):
        self.stats = {cat: {"count": 0, "size": 0} for cat in FILE_MAP.keys()}
        self.stats["Others"] = {"count": 0, "size": 0}

    def analyze_file(self, file_path):
        try:
            size = file_path.stat().st_size
            ext = file_path.suffix.lower()
            category = "Others"
            
            for cat, exts in FILE_MAP.items():
                if ext in exts:
                    category = cat
                    break
            
            self.stats[category]["count"] += 1
            self.stats[category]["size"] += size
        except:
            pass

    def get_report(self):
        return self.stats

    def reset(self):
        self.__init__()

class CoreEngine:
    def __init__(self, logger, analyzer):
        self.logger = logger
        self.analyzer = analyzer
        self.history = []
        self._stop_event = False

    def get_hash(self, path):
        h = hashlib.md5()
        try:
            with open(path, 'rb') as f:
                for chunk in iter(lambda: f.read(8192), b""):
                    h.update(chunk)
            return h.hexdigest()
        except:
            return None

    def execute(self, source, options):
        path = Path(source)
        if not path.exists():
            self.logger.write("Path not found.", "ERROR")
            return

        self.analyzer.reset()
        self.logger.write(f"--- START: {source} ---", "INFO")
        
        files = []
        if options['recursive']:
            files = [p for p in path.rglob("*") if p.is_file()]
        else:
            files = [p for p in path.iterdir() if p.is_file()]

        files = [f for f in files if f.name != LOG_FILE and f.name != os.path.basename(__file__)]
        total = len(files)
        
        if total == 0:
            self.logger.write("Folder is empty.", "WARN")
            return

        batch_history = []
        
        for idx, file in enumerate(files):
            if self._stop_event: break
            
            self.logger.set_status(f"Processing: {file.name}")
            self.logger.set_progress((idx / total) * 100)
            
            self.analyzer.analyze_file(file)

            try:
                dest_folder = "Others"
                if options['size_sort']:
                    s = file.stat().st_size
                    if s < 1024*1024: dest_folder = "Small"
                    elif s < 50*1024*1024: dest_folder = "Medium"
                    elif s < 500*1024*1024: dest_folder = "Large"
                    else: dest_folder = "Huge"
                else:
                    ext = file.suffix.lower()
                    for cat, exts in FILE_MAP.items():
                        if ext in exts:
                            dest_folder = cat
                            break
                
                final_dir = path / dest_folder
                if options['date_sort']:
                    dt = datetime.datetime.fromtimestamp(file.stat().st_mtime)
                    final_dir = final_dir / f"{dt.year}" / f"{dt.month:02d}"

                dest_path = final_dir / file.name

                if options['dry_run']:
                    self.logger.write(f"[DRY RUN] Move {file.name} -> {final_dir}", "SIM")
                    continue

                if not final_dir.exists():
                    final_dir.mkdir(parents=True)

                if dest_path.exists():
                    if options['duplicates']:
                        if self.get_hash(file) == self.get_hash(dest_path):
                            os.remove(file)
                            self.logger.write(f"Duplicate deleted: {file.name}", "WARN")
                            continue
                    
                    stem = file.stem
                    suff = file.suffix
                    c = 1
                    while dest_path.exists():
                        dest_path = final_dir / f"{stem}_{c}{suff}"
                        c += 1

                shutil.move(str(file), str(dest_path))
                batch_history.append((str(file), str(dest_path)))
                self.logger.write(f"Moved: {file.name}", "SUCCESS")

            except Exception as e:
                self.logger.write(f"Error {file.name}: {str(e)}", "ERROR")

        if not options['dry_run'] and batch_history:
            self.history.append(batch_history)
        
        self.logger.set_progress(100)
        self.logger.set_status("Ready.")
        self.logger.write("Operation finished.", "SUCCESS")

    def undo(self):
        if not self.history: return False
        batch = self.history.pop()
        self.logger.write("Starting Undo...", "INFO")
        
        dirs_to_clean = set()

        for src, dest in batch:
            try:
                if os.path.exists(dest):
                    shutil.move(dest, src)
                    dirs_to_clean.add(Path(dest).parent)
            except Exception as e:
                self.logger.write(f"Undo Error: {e}", "ERROR")

        sorted_dirs = sorted(list(dirs_to_clean), key=lambda p: len(str(p)), reverse=True)

        for folder in sorted_dirs:
            try:
                folder.rmdir()
                try:
                    folder.parent.rmdir()
                except OSError:
                    pass
            except OSError:
                pass

        self.logger.write("Undo completed.", "SUCCESS")
        return True

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry("900x650")
        self.minsize(800, 600)
        self.title(f"{APP_TITLE} v{APP_VERSION}")
        
        self.lang = "DE"
        self.theme = "light"
        
        self.init_vars()
        self.setup_styles()
        self.build_ui()
        
        self.logger_engine = EnterpriseLogger(self.log_box, self.progress_var, self.status_var)
        self.analyzer = AnalysisEngine()
        self.core = CoreEngine(self.logger_engine, self.analyzer)
        
        self.update_texts()

    def init_vars(self):
        self.path_var = tk.StringVar()
        self.status_var = tk.StringVar(value="System Ready")
        self.progress_var = tk.DoubleVar()
        
        self.opt_dup = tk.BooleanVar()
        self.opt_date = tk.BooleanVar()
        self.opt_size = tk.BooleanVar()
        self.opt_rec = tk.BooleanVar()
        self.opt_dry = tk.BooleanVar()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.colors = {
            "bg": "#f4f6f9", "fg": "#333", "panel": "#ffffff", 
            "accent": "#007bff", "success": "#28a745", "text": "#212529"
        }
        self.apply_theme_colors()

    def apply_theme_colors(self):
        bg = self.colors["bg"]
        fg = self.colors["text"]
        panel = self.colors["panel"]
        
        self.configure(bg=bg)
        self.style.configure("TFrame", background=bg)
        self.style.configure("TLabel", background=bg, foreground=fg)
        self.style.configure("TButton", font=("Segoe UI", 10))
        self.style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"), foreground=self.colors["accent"])
        self.style.configure("Panel.TFrame", background=panel, relief="flat")
        self.style.configure("TNotebook", background=bg)
        self.style.configure("TNotebook.Tab", padding=[10, 5], font=("Segoe UI", 10))

    def build_ui(self):
        self.menubar = tk.Menu(self)
        self.config(menu=self.menubar)
        
        self.menu_file = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="File", menu=self.menu_file)
        self.menu_file.add_command(label="Exit", command=self.quit)
        
        self.menu_view = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="View", menu=self.menu_view)
        
        self.lang_menu = tk.Menu(self.menu_view, tearoff=0)
        self.menu_view.add_cascade(label="Language", menu=self.lang_menu)
        self.lang_menu.add_command(label="Deutsch", command=lambda: self.set_lang("DE"))
        self.lang_menu.add_command(label="English", command=lambda: self.set_lang("EN"))
        self.lang_menu.add_command(label="فارسی", command=lambda: self.set_lang("FA"))
        
        self.theme_menu = tk.Menu(self.menu_view, tearoff=0)
        self.menu_view.add_cascade(label="Theme", menu=self.theme_menu)
        self.theme_menu.add_command(label="Dark", command=lambda: self.set_theme("dark"))
        self.theme_menu.add_command(label="Light", command=lambda: self.set_theme("light"))

        main_container = ttk.Frame(self)
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True)

        self.tab_dash = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_dash, text="Dashboard")
        self.build_dashboard(self.tab_dash)

        self.tab_stats = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_stats, text="Analytics")
        self.build_analytics(self.tab_stats)

        status_frame = tk.Frame(self, bg="#e9ecef", height=25)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.lbl_status = tk.Label(status_frame, textvariable=self.status_var, bg="#e9ecef", anchor="w", padx=10)
        self.lbl_status.pack(side=tk.LEFT)
        
        self.sys_info = tk.Label(status_frame, text=f"{platform.system()} | Python {platform.python_version()}", bg="#e9ecef", fg="#6c757d", padx=10)
        self.sys_info.pack(side=tk.RIGHT)

    def build_dashboard(self, parent):
        header = ttk.Label(parent, text=APP_TITLE, style="Header.TLabel")
        header.pack(pady=20)

        src_frame = ttk.LabelFrame(parent, text="Source", padding=15)
        src_frame.pack(fill=tk.X, padx=20, pady=5)
        
        entry = ttk.Entry(src_frame, textvariable=self.path_var, font=("Consolas", 10))
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        btn_browse = tk.Button(src_frame, text="...", command=self.browse, bg=self.colors["accent"], fg="white", font=("Arial", 10, "bold"))
        btn_browse.pack(side=tk.RIGHT)
        self.btn_browse_ref = btn_browse

        opt_frame = ttk.LabelFrame(parent, text="Options", padding=15)
        opt_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.chk_dup = ttk.Checkbutton(opt_frame, variable=self.opt_dup)
        self.chk_dup.grid(row=0, column=0, sticky="w", padx=10, pady=5)
        
        self.chk_date = ttk.Checkbutton(opt_frame, variable=self.opt_date)
        self.chk_date.grid(row=0, column=1, sticky="w", padx=10, pady=5)
        
        self.chk_size = ttk.Checkbutton(opt_frame, variable=self.opt_size)
        self.chk_size.grid(row=1, column=0, sticky="w", padx=10, pady=5)
        
        self.chk_rec = ttk.Checkbutton(opt_frame, variable=self.opt_rec)
        self.chk_rec.grid(row=1, column=1, sticky="w", padx=10, pady=5)
        
        self.chk_dry = ttk.Checkbutton(opt_frame, variable=self.opt_dry)
        self.chk_dry.grid(row=2, column=0, columnspan=2, sticky="w", padx=10, pady=5)

        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.btn_start = tk.Button(btn_frame, command=self.start_process, bg="#28a745", fg="white", font=("Segoe UI", 11, "bold"), height=2)
        self.btn_start.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.btn_undo = tk.Button(btn_frame, command=self.undo_process, bg="#dc3545", fg="white", font=("Segoe UI", 11), height=2, state=tk.DISABLED)
        self.btn_undo.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))

        self.progress = ttk.Progressbar(parent, variable=self.progress_var)
        self.progress.pack(fill=tk.X, padx=20, pady=5)

        log_frame = ttk.Frame(parent)
        log_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        self.log_box = tk.Text(log_frame, height=8, state=tk.DISABLED, font=("Consolas", 9), bg="#1e1e1e", fg="#00ff00")
        self.log_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.log_box.tag_config("error", foreground="#ff4444")
        self.log_box.tag_config("success", foreground="#00ff00")
        self.log_box.tag_config("sim", foreground="#00ccff")
        
        sb = ttk.Scrollbar(log_frame, command=self.log_box.yview)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        self.log_box['yscrollcommand'] = sb.set

    def build_analytics(self, parent):
        cols = ("Category", "Count", "Size")
        self.tree = ttk.Treeview(parent, columns=cols, show="headings")
        self.tree.heading("Category", text="Category")
        self.tree.heading("Count", text="Count")
        self.tree.heading("Size", text="Size (MB)")
        self.tree.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        btn_refresh = ttk.Button(parent, text="Refresh Data", command=self.refresh_stats)
        btn_refresh.pack(pady=10)

    def browse(self):
        p = filedialog.askdirectory()
        if p: self.path_var.set(p)

    def set_lang(self, lang):
        self.lang = lang
        self.update_texts()

    def update_texts(self):
        t = LANGUAGES[self.lang]
        
        self.menubar.entryconfigure(1, label=t['menu_file']) # File
        self.menubar.entryconfigure(2, label=t['menu_view']) # View
        self.menu_file.entryconfigure(0, label=t['menu_exit'])
        self.menu_view.entryconfigure(0, label=t['menu_lang'])
        self.menu_view.entryconfigure(1, label=t['menu_theme'])

        self.notebook.tab(0, text=t['tab_dash'])
        self.notebook.tab(1, text=t['tab_stats'])
        
        for child in self.tab_dash.winfo_children():
            if isinstance(child, ttk.LabelFrame):
                if child == self.tab_dash.winfo_children()[1]: child.config(text=t['grp_source'])
                if child == self.tab_dash.winfo_children()[2]: child.config(text=t['grp_options'])

        self.btn_browse_ref.config(text=t['browse'])
        self.chk_dup.config(text=t['opt_dup'])
        self.chk_date.config(text=t['opt_date'])
        self.chk_size.config(text=t['opt_size'])
        self.chk_rec.config(text=t['opt_rec'])
        self.chk_dry.config(text=t['opt_dry'])
        self.btn_start.config(text=t['start'])
        self.btn_undo.config(text=t['undo'])
        
        self.tree.heading("Category", text=t['col_cat'])
        self.tree.heading("Count", text=t['col_count'])
        self.tree.heading("Size", text=t['col_size'])

    def set_theme(self, theme):
        if theme == "dark":
            bg, fg, panel = "#2b2b2b", "#ffffff", "#3a3a3a"
            self.log_box.config(bg="#000", fg="#fff")
        else:
            bg, fg, panel = "#f4f6f9", "#333", "#ffffff"
            self.log_box.config(bg="#1e1e1e", fg="#00ff00")
            
        self.configure(bg=bg)
        self.style.configure("TFrame", background=bg)
        self.style.configure("TLabel", background=bg, foreground=fg)
        self.style.configure("TCheckbutton", background=panel, foreground=fg)
        self.style.configure("TLabelframe", background=panel, foreground=fg)
        self.style.configure("TLabelframe.Label", background=panel, foreground=fg)
        
        self.lbl_status.config(bg=bg, fg=fg)

    def start_process(self):
        p = self.path_var.get()
        
        if not p:
            msg = LANGUAGES[self.lang]['msg_select_folder']
            messagebox.showwarning("Warning", msg)
            return

        if not os.path.exists(p):
            msg = LANGUAGES[self.lang]['msg_error_path']
            messagebox.showerror("Error", msg)
            return
        
        self.btn_start.config(state=tk.DISABLED)
        self.btn_undo.config(state=tk.DISABLED)
        self.progress_var.set(0)
        
        opts = {
            'duplicates': self.opt_dup.get(),
            'date_sort': self.opt_date.get(),
            'size_sort': self.opt_size.get(),
            'recursive': self.opt_rec.get(),
            'dry_run': self.opt_dry.get()
        }
        
        t = threading.Thread(target=self.run_thread, args=(p, opts), daemon=True)
        t.start()

    def run_thread(self, p, opts):
        self.core.execute(p, opts)
        self.after(0, self.on_finish)

    def on_finish(self):
        self.btn_start.config(state=tk.NORMAL)
        self.btn_undo.config(state=tk.NORMAL)
        self.refresh_stats()
        messagebox.showinfo("Done", LANGUAGES[self.lang]['msg_success'])

    def undo_process(self):
        if self.core.undo():
            messagebox.showinfo("Undo", "Restored.")
            self.btn_undo.config(state=tk.DISABLED)
        else:
            messagebox.showinfo("Info", "Nothing to undo.")

    def refresh_stats(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        stats = self.analyzer.get_report()
        for cat, data in stats.items():
            if data["count"] > 0:
                size_mb = data["size"] / (1024 * 1024)
                self.tree.insert("", tk.END, values=(cat, data["count"], f"{size_mb:.2f}"))

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()