import tkinter as tk
from app_tab_handler import AppTabHandler
from general_metrics_tab import GeneralMetricsTab
from mission_list_tab import MissionListTab
from users_tab import UsersTab
from chart_tab import ChartTab
from resources_tab import ResourcesTab
from filter_tab import FilterTab


class MissionsApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Análisis de Misiones")

        # initial 1000x600 size
        self.root.geometry("1000x600")

        self.tab_handler = AppTabHandler(self.root)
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

    def run(self):
        self.root.mainloop()
