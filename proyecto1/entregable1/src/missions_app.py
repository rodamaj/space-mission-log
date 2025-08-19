import tkinter as tk
from app_tab_handler import AppTabHandler
from general_metrics_tab import GeneralMetricsTab
from mission_list_tab import MissionListTab
from file_selector_window import FileSelectorWindow
from users_tab import UsersTab
from chart_tab import ChartTab
from resources_tab import ResourcesTab
from filter_tab import FilterTab


class MissionsApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Escoge un archivo de misiones")
        # picker size
        self.root.geometry("800x200")
        # launch picker
        FileSelectorWindow(self.root, self.continue_to_gui)

    def continue_to_gui(self, file=None):
        print(f"Archivo seleccionado: {file}")
        self.root.withdraw()
        self.set_main_window()

    def set_main_window(self):
        main_window = tk.Toplevel(self.root)
        main_window.title("Análisis de Misiones")
        # main window initial size
        main_window.geometry("1000x600")

        self.tab_handler = AppTabHandler(main_window)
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
        self.root.destroy()

    def run(self):
        self.root.mainloop()
