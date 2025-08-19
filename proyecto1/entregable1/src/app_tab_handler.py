from tkinter import ttk
from string import ascii_lowercase


class AppTabHandler:
    def __init__(self, root):
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabs = []

    def set_tabs(self, tab_types):
        for Tab in tab_types:
            self.add_tab(Tab(self.notebook))

    def add_tab(self, tab):
        self.notebook.add(
            tab.frame, text=f"{ascii_lowercase[len(self.tabs)]}. {tab.title}"
        )
        self.tabs.append(tab)
