from app_tab import AppTab
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (FigureCanvasTkAgg, 
NavigationToolbar2Tk)

class ChartTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Gráfico")
        self.__set_content()

    def __set_content(self):
        # TODO: make this dynamic with the data from the file
        # random data for the chart
        x = ["pending", "failed", "completed"]
        y = [10, 4, 12]
        colors = ['skyblue', 'salmon', 'lightgreen']

        fig = Figure(figsize=(10, 8), dpi=100)
        plot1 = fig.add_subplot(111)

        # creating a figure whit mathplotlib
        plot1.bar(x, y, color=colors)
        plot1.set_title("Resultados de las misiones")
        plot1.set_xlabel("Resultados")
        plot1.set_ylabel("Cantidad")

        # creating a canvas to display the figure
        canvas = FigureCanvasTkAgg(fig, master=self.frame)
        canvas.draw()
        # placing the canvas on the Tkinter window
        canvas.get_tk_widget().pack()