from tkinter import ttk
from string import ascii_lowercase


class AppTabHandler:
    def __init__(self, root):
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabs = []

    def set_tabs(self, tab_types):
        """Creates tabs with the given types and adds them"""
        for Tab in tab_types:
            self.__add_tab(Tab(self.notebook))

    def __add_tab(self, tab):
        self.notebook.add(tab.frame, text=self.__get_tab_title(tab.title))
        self.tabs.append(tab)

    def __get_tab_title(self, tab_title):
        """Returns a tab title with a letter prefix, depending on its position in the tab bar"""
        return f"{ascii_lowercase[len(self.tabs)]}. {tab_title}"
