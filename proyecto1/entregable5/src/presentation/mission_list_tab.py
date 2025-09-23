from .app_tab import AppTab
from tkinter import ttk


class MissionListTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Lista de misiones")
        self.__set_content()

    def __set_content(self):
        # set the hierarchical treeview
        self.tree_misiones = ttk.Treeview(
            self.frame, columns=("fecha",), show="tree headings"
        )
        self.tree_misiones.heading("#0", text="Misión")
        self.tree_misiones.heading("fecha", text="Fecha")

        # configure columns
        self.tree_misiones.column("#0", width=200)
        self.tree_misiones.column("fecha", width=150)

        # set sample data
        mision_alfa = self.tree_misiones.insert(
            "", "end", text="Misión Alfa", values=("",)
        )
        self.tree_misiones.insert(
            mision_alfa, "end", text="Fecha 1", values=("2023-01-05",)
        )
        self.tree_misiones.insert(
            mision_alfa, "end", text="Fecha 2", values=("2023-02-10",)
        )

        mision_beta = self.tree_misiones.insert(
            "", "end", text="Misión Beta", values=("",)
        )
        self.tree_misiones.insert(
            mision_beta, "end", text="Fecha 1", values=("2023-03-01",)
        )

        self.tree_misiones.item(mision_alfa, open=True)
        self.tree_misiones.item(mision_beta, open=True)

        # a scrollbar for this tab
        scrollbar_misiones = ttk.Scrollbar(
            self.frame, orient="vertical", command=self.tree_misiones.yview
        )
        self.tree_misiones.configure(yscrollcommand=scrollbar_misiones.set)

        # position widgets
        self.tree_misiones.pack(
            side="left", fill="both", expand=True, padx=(10, 0), pady=10
        )
        scrollbar_misiones.pack(side="right", fill="y", padx=(0, 10), pady=10)
