from domain.get_mission_pair import get_mission_pair
from .app_tab import AppTab
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import ttk
import numpy as np
import matplotlib.cm as cm


class ChartTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Gráfico", missions)
        self.canvas = None
        self.__set_content()

    def __set_content(self):
        header_frame = ttk.Frame(self.frame)
        header_frame.pack(fill="x", padx=30, pady=(20, 5))

        title_label = ttk.Label(header_frame, text="Mostrar Gráficos", style="Title.TLabel")
        title_label.pack(anchor="w")

        subtitle_label = ttk.Label(
            header_frame,
            text="Muestra gráficos de barras con distintos resultados",
            style="TLabel"
        )
        subtitle_label.pack(anchor="w", pady=(5, 15))

        button_frame = ttk.Frame(self.frame)
        button_frame.pack(pady=10)

        btn_status = ttk.Button(button_frame, text="Por Status", command=lambda: self.graph("status"))
        btn_status.pack(side="left", padx=5)

        btn_username = ttk.Button(button_frame, text="Por Usuarios", command=lambda: self.graph("username"))
        btn_username.pack(side="left", padx=5)

    def graph(self, target):
        # Earase previous canvas if exists
        if self.canvas:
            self.canvas.get_tk_widget().destroy()
            self.canvas = None

        # Get data
        x, y = get_mission_pair(self.missions, target)

        norm = np.linspace(0, 1, len(x))
        colors = cm.tab30(norm)

        fig = Figure(figsize=(12, 8), dpi=100)
        ax = fig.add_subplot(111)

        ax.bar(x, y, color=colors, width=0.6)

        ax.set_title("Resultados de las misiones")
        ax.set_xlabel("Resultados")
        ax.set_ylabel("Cantidad")
        
        for label in ax.get_xticklabels():
            label.set_rotation(45)
            label.set_ha("right")

        # Fix layout
        fig.tight_layout()

        # Create and pack canvas
        self.canvas = FigureCanvasTkAgg(fig, master=self.frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill="both", expand=True)
