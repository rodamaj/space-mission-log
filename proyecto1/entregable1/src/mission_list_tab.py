from app_tab import AppTab
from tkinter import ttk


class MissionListTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "a. Lista de misiones")
        self.set_content()

    def set_content(self):
        # Crear el Treeview jerárquico
        self.tree_misiones = ttk.Treeview(
            self.frame, columns=("fecha",), show="tree headings"
        )
        self.tree_misiones.heading("#0", text="Misión")
        self.tree_misiones.heading("fecha", text="Fecha")

        # Configurar columnas
        self.tree_misiones.column("#0", width=200)
        self.tree_misiones.column("fecha", width=150)

        # TODO(any): esto son datos de ejemplo, hace falta implementar que se lean datos del archivo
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

        # scrollbar para la pestana fechas
        scrollbar_misiones = ttk.Scrollbar(
            self.frame, orient="vertical", command=self.tree_misiones.yview
        )
        self.tree_misiones.configure(yscrollcommand=scrollbar_misiones.set)

        # Posicionar widgets
        self.tree_misiones.pack(
            side="left", fill="both", expand=True, padx=(10, 0), pady=10
        )
        scrollbar_misiones.pack(side="right", fill="y", padx=(0, 10), pady=10)
