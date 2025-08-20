from app_tab import AppTab
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, 
NavigationToolbar2Tk)

class ChartTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Gráfico")
        self.__set_content()

    def __set_content(self):
        x = ["A", "B", "C"]
        y = [10, 6, 12]
        fig = Figure(figsize=(10, 8), dpi=100)
        plot1 = fig.add_subplot(111)

        plot1.bar(x, y)
        plot1.set_title("Gráfico de barras")
        plot1.set_xlabel("Categorías")
        plot1.set_ylabel("Valores")

        canvas = FigureCanvasTkAgg(fig, master=self.frame)
        canvas.draw()
        # placing the canvas on the Tkinter window
        canvas.get_tk_widget().pack()