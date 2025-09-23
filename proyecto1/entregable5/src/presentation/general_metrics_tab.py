from .app_tab import AppTab
from tkinter import ttk


class GeneralMetricsTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Métricas generales")
        self.__set_content()

    def __set_content(self):
        self.general_metrics_treeview = ttk.Treeview(
            self.frame, columns=("valor", "cambio"), show="tree headings", height=6
        )
        self.general_metrics_treeview.pack(fill="x", padx=10, pady=(10, 5))

        # configure headings
        self.general_metrics_treeview.heading("#0", text="Métrica")
        self.general_metrics_treeview.heading("valor", text="Total")
        self.general_metrics_treeview.heading("cambio", text="Porcentaje")

        # configure columns (only those defined in columns)
        self.general_metrics_treeview.column("#0", width=250)
        self.general_metrics_treeview.column("valor", width=100)
        self.general_metrics_treeview.column("cambio", width=100)

        # set sample data
        self.general_metrics_treeview.insert(
            "", "end", text="Total de usuarios", values=("FALTA", "FALTA%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Total de usuarios diferentes", values=("FALTA", "FALTA%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Total de misiones", values=("FALTA", "FALTA%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Total de éxitos", values=("FALTA", "FALTA%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Total de fracasos", values=("FALTA", "FALTA%")
        )
