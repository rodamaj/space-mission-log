from app_tab import AppTab
import tkinter as tk
from tkinter import ttk, filedialog


class GeneralTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "General")
        self.inputFile = tk.StringVar()
        self.set_content()

    def set_content(self):
        # Crear selector de archivo
        self.create_file_selector(self.frame)

        self.tree_metricasGeneral = ttk.Treeview(
            self.frame, columns=("valor", "cambio"), show="tree headings", height=6
        )
        self.tree_metricasGeneral.pack(fill="x", padx=10, pady=(10, 5))

        # Configurar headers
        self.tree_metricasGeneral.heading("#0", text="Métrica")
        self.tree_metricasGeneral.heading("valor", text="Total")
        self.tree_metricasGeneral.heading("cambio", text="Porcentaje")

        # Configurar columnas (solo las que definiste en columns)
        self.tree_metricasGeneral.column("#0", width=250)
        self.tree_metricasGeneral.column("valor", width=100)
        self.tree_metricasGeneral.column("cambio", width=100)

        # Insertar datos de ejemplo
        self.tree_metricasGeneral.insert(
            "", "end", text="Total de usuarios", values=("FALTA", "FALTA%")
        )
        self.tree_metricasGeneral.insert(
            "", "end", text="Total de usuarios diferentes", values=("FALTA", "FALTA%")
        )
        self.tree_metricasGeneral.insert(
            "", "end", text="Total de misiones", values=("FALTA", "FALTA%")
        )
        self.tree_metricasGeneral.insert(
            "", "end", text="Total de éxitos", values=("FALTA", "FALTA%")
        )
        self.tree_metricasGeneral.insert(
            "", "end", text="Total de fracasos", values=("FALTA", "FALTA%")
        )

    def create_file_selector(self, frame):
        """Crear el selector de archivo en la pestaña"""
        frameFile = ttk.Frame(frame)
        frameFile.pack(fill="x", padx=10, pady=(5, 10))

        ttk.Label(frameFile, text="Archivo:").pack(side="left")
        entryFile = ttk.Entry(frameFile, textvariable=self.inputFile, width=50)
        entryFile.pack(side="left", padx=5, fill="x", expand=True)
        btnExaminate = ttk.Button(
            frameFile, text="Examinar...", command=self.selectInputFile
        )
        btnExaminate.pack(side="right")

    def selectInputFile(self):
        """Abrir diálogo para seleccionar archivo"""
        file = filedialog.askopenfilename(
            title="Seleccione el archivo de entrada",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )
        if file:
            self.inputFile.set(file)
            print(f"Archivo seleccionado: {file}")
