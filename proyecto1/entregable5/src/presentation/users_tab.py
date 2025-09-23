from .app_tab import AppTab
from tkinter import ttk


class UsersTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Usuarios")
        self.__set_content()

    def __set_content(self):
        # top frame for the combobox
        top_frame = ttk.Frame(self.frame)
        top_frame.pack(fill="x", padx=10, pady=(10, 5))

        # set label
        ttk.Label(top_frame, text="Seleccionar Usuario:").pack(
            side="left", padx=(0, 10)
        )

        # set combobox
        self.user_combobox = ttk.Combobox(
            top_frame,
            values=["Usuario 1", "Usuario 2", "Usuario 3"],
            state="readonly",
            width=20,
        )
        self.user_combobox.pack(side="left")
        self.user_combobox.set("Usuario 1")  # default value

        # set treeview frame
        tree_frame = ttk.Frame(self.frame)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        # set missions by user treeview
        self.user_treeview = ttk.Treeview(
            tree_frame, columns=("fecha", "estado"), show="headings"
        )
        self.user_treeview.heading("#1", text="Misión")
        self.user_treeview.heading("fecha", text="Fecha")
        self.user_treeview.heading("estado", text="Estado")

        # configure columns
        self.user_treeview.column("#1", width=200)
        self.user_treeview.column("fecha", width=150)
        self.user_treeview.column("estado", width=100)

        # scrollbar for user treeview
        user_scrollbar = ttk.Scrollbar(
            tree_frame, orient="vertical", command=self.user_treeview.yview
        )
        self.user_treeview.configure(yscrollcommand=user_scrollbar.set)

        # Posicionar treeview y scrollbar
        self.user_treeview.pack(side="left", fill="both", expand=True)
        user_scrollbar.pack(side="right", fill="y")
