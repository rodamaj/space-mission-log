from app_tab import AppTab
import tkinter as tk
from tkinter import ttk, filedialog


class GeneralMetricsTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "f. Métricas generales")
        self.input_file = tk.StringVar()
        self.set_content()

    def set_content(self):
        self.create_file_selector(self.frame)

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

    def create_file_selector(self, frame):
        """Creates file selector in the frame"""

        frame_file = ttk.Frame(frame)
        frame_file.pack(fill="x", padx=10, pady=(5, 10))

        ttk.Label(frame_file, text="Archivo:").pack(side="left")
        entry_file = ttk.Entry(frame_file, textvariable=self.input_file, width=50)
        entry_file.pack(side="left", padx=5, fill="x", expand=True)
        examinate_btn = ttk.Button(
            frame_file, text="Examinar...", command=self.select_input_file
        )
        examinate_btn.pack(side="right")

    def select_input_file(self):
        """Open dialog to select an input file"""

        file = filedialog.askopenfilename(
            title="Seleccione el archivo de entrada",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )

        if file:
            self.input_file.set(file)
            print(f"Archivo seleccionado: {file}")
