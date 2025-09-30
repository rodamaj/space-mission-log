import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import threading
import queue

from domain.get_mission_count import get_mission_count, MissionCountCriteria
from .app_tab_handler import AppTabHandler
from .general_metrics_tab import GeneralMetricsTab
from .mission_list_tab import MissionListTab
from .file_selector_window import FileSelectorWindow
from .users_tab import UsersTab
from .chart_tab import ChartTab
from .resources_tab import ResourcesTab
from .filter_tab import FilterTab
from domain.get_missions import get_missions


class MissionsApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Analizador de Misiones Espaciales")
        self.root.geometry("900x250")
        self.root.configure(bg="#B9E5E8")

        self.queue = queue.Queue()
        self.loading_window = None
        self.status_var = tk.StringVar(master=self.root, value="Cargando archivo…")

        # Configure modern style
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.__configure_styles()

        # launch picker
        FileSelectorWindow(self.root, on_close=self.__continue_to_gui)

    def __continue_to_gui(self, filename=None):
        if not filename:
            print("No file selected")
            # TODO: display GUI error
            return

        # show a loading window while we parse in background
        self.__show_loading()

        def process_file(path):
            try:
                # Heavy work: read and parse
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
                missions = get_missions(text)
                # Send result back to UI thread
                self.queue.put(("ok", missions))
            except Exception as e:
                self.queue.put(("error", e))

        # start background thread (daemon so it won't block app exit)
        threading.Thread(target=process_file, args=(filename,), daemon=True).start()
        # start polling the queue for results/progress
        self.__poll_queue()

    def __show_loading(self):
        if self.loading_window is not None:
            return

        window = tk.Toplevel(self.root)
        window.title("Cargando…")
        window.geometry("360x120")
        window.configure(bg="#B9E5E8")
        window.transient(self.root)
        window.grab_set()

        label = tk.Label(
            window,
            textvariable=self.status_var,
            bg="#B9E5E8",
            fg="#4A628A",
            font=("Segoe UI", 12, "bold"),
        )
        label.pack(expand=True, fill="both", padx=20, pady=20)

        bar = ttk.Progressbar(window, mode="indeterminate")
        bar.pack(fill="x", padx=20, pady=(0, 20))
        bar.start(10)
        self.loading_window = window

    def __hide_loading(self):
        if self.loading_window is not None:
            try:
                self.loading_window.destroy()
            except Exception:
                pass
            self.loading_window = None

    def __poll_queue(self):
        """Poll results coming from process file thread without blocking the UI."""
        try:
            while True:
                msg_type, payload = self.queue.get_nowait()
                if msg_type == "ok":
                    missions = payload
                    # close loading UI and advance to main window
                    self.__hide_loading()
                    self.root.withdraw()
                    self.__set_main_window(missions)
                    return

                elif msg_type == "error":
                    self.__hide_loading()
                    messagebox.showerror(
                        "Error al cargar el archivo",
                        f"Ocurrió un problema al leer o procesar el archivo.\n\nDetalle: {payload}",
                    )
                    return

                elif msg_type == "progress":
                    self.status_var.set(str(payload))

        except queue.Empty:
            pass

        # poll every 50 ms (~20 times a second)
        self.root.after(50, self.__poll_queue)

    def __configure_styles(self):
        """Configure UI styles"""
        # Main notebook configuration
        self.style.configure(
            "TNotebook",
            background="#B9E5E8",
            borderwidth=0,
            relief="flat",
            highlightthickness=0,
        )

        # Tab styles
        self.style.configure(
            "TNotebook.Tab",
            background="#DFF2EB",
            foreground="#4A628A",
            padding=[24, 12],
            font=("Segoe UI", 10),
            borderwidth=0,
            relief="flat",
            focuscolor="none",
        )
        self.style.map(
            "TNotebook.Tab",
            background=[("selected", "#7AB2D3"), ("active", "#B9E5E8")],
            foreground=[("selected", "white"), ("active", "#4A628A")],
        )

        # Treeview styles
        self.style.configure(
            "Treeview",
            background="#DFF2EB",
            foreground="#4A628A",
            rowheight=28,
            fieldbackground="#DFF2EB",
            font=("Segoe UI", 9),
            borderwidth=1,
            relief="solid",
        )
        self.style.configure(
            "Treeview.Heading",
            background="#7AB2D3",
            foreground="white",
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
            relief="flat",
        )
        self.style.map(
            "Treeview",
            background=[("selected", "#7AB2D3")],
            foreground=[("selected", "white")],
        )

        # Frame styles - layered design
        self.style.configure("TFrame", background="#B9E5E8")
        self.style.configure(
            "Card.TFrame", background="#DFF2EB", borderwidth=0, relief="flat"
        )

        # Label styles
        self.style.configure(
            "TLabel", background="#B9E5E8", foreground="#4A628A", font=("Segoe UI", 10)
        )
        self.style.configure(
            "Title.TLabel",
            background="#B9E5E8",
            foreground="#4A628A",
            font=("Segoe UI", 16, "bold"),
        )
        self.style.configure(
            "Subtitle.TLabel",
            background="#DFF2EB",
            foreground="#4A628A",
            font=("Segoe UI", 11, "bold"),
        )
        self.style.configure(
            "Info.TLabel",
            background="#B9E5E8",
            foreground="#7AB2D3",
            font=("Segoe UI", 9),
        )

        # Combobox styles - modern accent
        self.style.configure(
            "TCombobox",
            fieldbackground="#DFF2EB",
            background="#7AB2D3",
            foreground="#4A628A",
            borderwidth=1,
            relief="solid",
        )

        # Button styles for future use
        self.style.configure(
            "TButton",
            background="#7AB2D3",
            foreground="white",
            font=("Segoe UI", 10),
            borderwidth=0,
            focuscolor="none",
        )
        self.style.map("TButton", background=[("active", "#4A628A")])

    def __set_main_window(self, missions):
        main_window = tk.Toplevel(self.root)
        main_window.title("Sistema de Análisis de Misiones")
        main_window.geometry("1400x800")
        main_window.configure(bg="#B9E5E8")

        # Add header
        header_frame = tk.Frame(main_window, bg="#7AB2D3", height=100)
        header_frame.pack(fill="x", padx=20, pady=(20, 0))

        title_frame = tk.Frame(header_frame, bg="#7AB2D3")
        title_frame.pack(expand=True, fill="both")

        header_label = tk.Label(
            title_frame,
            text="Sistema de Análisis de Misiones",
            bg="#7AB2D3",
            fg="white",
            font=("Segoe UI", 20, "bold"),
        )
        header_label.pack(pady=(20, 8))

        # Add mission statistics as subtitle
        total_count, _ = get_mission_count(missions)
        _, success_rate = get_mission_count(missions, MissionCountCriteria.SUCCESS)

        stats_text = f"Misiones cargadas: {total_count} | Tasa de éxito: {success_rate:.1f}% | Base de datos actualizada"
        mission_count_label = tk.Label(
            title_frame,
            text=stats_text,
            bg="#7AB2D3",
            fg="white",
            font=("Segoe UI", 12, "bold"),
        )
        mission_count_label.pack(pady=(0, 20))

        self.tab_handler = AppTabHandler(main_window, missions)
        # order established in the asssignment description
        self.tab_handler.set_tabs(
            [
                MissionListTab,
                UsersTab,
                ChartTab,
                ResourcesTab,
                FilterTab,
                GeneralMetricsTab,
            ]
        )

        main_window.wait_window()

        # once the main window is closed, return to file picker
        self.root.deiconify()

    def run(self):
        """Run the application"""
        self.root.mainloop()
