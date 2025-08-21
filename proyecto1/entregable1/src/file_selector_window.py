import tkinter as tk
from tkinter import ttk, filedialog


class FileSelectorWindow:
    def __init__(self, root, on_close):
        self.input_filename = tk.StringVar()
        self.on_close = on_close

        self.__set_content(root)

    def __set_content(self, window):
        """Creates file selector in the window"""

        file_frame = ttk.Frame(window)
        file_frame.pack(fill="x", padx=10, pady=(5, 10))

        ttk.Label(file_frame, text="Archivo:").pack(side="left")
        ttk.Entry(file_frame, textvariable=self.input_filename, width=50).pack(
            side="left", padx=5, fill="x", expand=True
        )

        ttk.Button(
            file_frame, text="Examinar...", command=self.__select_input_file
        ).pack(side="right")

        # TODO: remove continue feature in next deliverable
        continue_frame = ttk.Frame(window)
        continue_frame.pack(fill="x", padx=30, pady=(5, 10))

        ttk.Label(continue_frame, text="o bien, por ahora (entregable 1):").pack(
            side="top"
        )
        ttk.Button(
            continue_frame,
            text="Continuar a la interfaz",
            command=self.on_close,
        ).pack(side="bottom")

    def __select_input_file(self):
        """Open dialog to select an input file"""

        file = filedialog.askopenfilename(
            title="Seleccione el archivo de entrada",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")],
        )

        self.input_filename.set(file)
        self.on_close(file)
