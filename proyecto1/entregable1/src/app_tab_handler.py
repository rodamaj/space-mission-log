from tkinter import ttk


class AppTabHandler:
    def __init__(self, root):
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabs = {}

    def set_tabs(self, tab_types):
        for Tab in tab_types:
            self.add_tab(Tab(self.notebook))

    def add_tab(self, tab):
        self.tabs[tab.title] = tab
        self.notebook.add(tab.frame, text=tab.title)
