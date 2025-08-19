import tkinter as tk
from app_tab_handler import AppTabHandler
from general_tab import GeneralTab
from mission_list_tab import MissionListTab
from users_tab import UsersTab
from chart_tab import ChartTab
from resources_tab import ResourcesTab
from filter_tab import FilterTab


class MissionsApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Análisis de Misiones")

        # initial 800x600 size
        self.root.geometry("800x600")

        self.tab_handler = AppTabHandler(self.root)
        self.tab_handler.set_tabs(
            [GeneralTab, MissionListTab, UsersTab, ChartTab, ResourcesTab, FilterTab]
        )

    def run(self):
        self.root.mainloop()
