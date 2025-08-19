import tkinter as tk
from app_notebook import AppNotebook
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

        # notebook handles tabs
        self.notebook = self.create_app_notebook()

    def create_app_notebook(self):
        notebook = AppNotebook(self.root)
        notebook.add_tab(GeneralTab(notebook))
        notebook.add_tab(MissionListTab(notebook))
        notebook.add_tab(UsersTab(notebook))
        notebook.add_tab(ChartTab(notebook))
        notebook.add_tab(ResourcesTab(notebook))
        notebook.add_tab(FilterTab(notebook))
        return notebook

    def run(self):
        self.root.mainloop()
