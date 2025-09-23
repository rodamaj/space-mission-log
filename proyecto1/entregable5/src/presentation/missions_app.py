import tkinter as tk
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
        self.root.title("Escoge un archivo de misiones")
        # picker size
        self.root.geometry("800x200")
        # launch picker
        FileSelectorWindow(self.root, self.__continue_to_gui)

    def __continue_to_gui(self, file=None):
        if not file:
            print("No file selected")
            # TODO: display GUI error
            return

        try:
            with open(file, "r", encoding="utf-8") as f:
                missions = get_missions(f.read())
                # TODO: pass missions to tabs
        except Exception as e:
            print(f"Error: {e}")
            # TODO: display GUI error
            return

        self.root.withdraw()
        self.__set_main_window()

    def __set_main_window(self):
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
        """Run the application"""
        self.root.mainloop()
