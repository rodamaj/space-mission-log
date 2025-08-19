from tkinter import ttk


class AppNotebook:
    def __init__(self, root):
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        self.tabs = {}

    def add_tab(self, tab_name):
        tab_frame = ttk.Frame(self.notebook)
        self.notebook.add(tab_frame, text=tab_name)
        self.tabs[tab_name] = tab_frame

    def get_tab(self, tab_name):
        return self.tabs[tab_name]
