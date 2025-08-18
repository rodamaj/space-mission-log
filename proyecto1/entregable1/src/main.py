# libreria para la interfaz en python
import tkinter as tk
from tkinter import ttk

## clase que contiene titulos, medidas y detalles de la interfaz basica
class MisionesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Análisis de Misiones")
        # el size inicial sera de 800x600 pero la interfaz sera responsive
        self.root.geometry("800x600")
        
        # Crear el notebook (pestañas)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Crear las 6 pestañas
        self.create_tabs()
    
    def create_tabs(self):
        # Lista con los nombres de las pestañas
        tab_names = [
            "Misiones y Fechas",
            "Misiones por Usuario", 
            "Gráfico de Resultados",
            "Top Recursos",
            "Filtros Interdependientes",
            "Extra"
        ]
        
        # Crear cada pestaña como un Frame vacío
        self.tabs = {}
        for tab_name in tab_names:
            # Crear frame para la pestaña
            tab_frame = ttk.Frame(self.notebook)
            
            # Agregar la pestaña al notebook
            self.notebook.add(tab_frame, text=tab_name)
            
            # Guardar referencia al frame
            self.tabs[tab_name] = tab_frame

def main():
    # creacion la ventana principal
    root = tk.Tk()
    
    # creacion la aplicación
    app = MisionesApp(root)
    
    # Iniciar el bucle principal
    root.mainloop()

if __name__ == "__main__":
    main()
