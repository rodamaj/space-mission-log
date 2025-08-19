from tkinter import ttk


class AppTab:
    def __init__(self, parent, title):
        self.frame = ttk.Frame(parent.notebook)
        self.title = title
