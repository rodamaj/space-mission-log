from tkinter import ttk


class AppTab:
    # doc para que sea facil agregar colores a las pestanas que faltan de implementar
    # Colores principales (azules)
    COLOR_PRIMARY_LIGHT = '#B9E5E8'    # Azul claro suave
    COLOR_PRIMARY_MEDIUM = '#7AB2D3'   # Azul medio
    COLOR_PRIMARY_DARK = '#4A628A'     # Azul oscuro
    
    # Colores secundarios
    COLOR_SECONDARY_LIGHT = '#DFF2EB'  # Verde claro
    COLOR_WHITE = 'white'
    
    def __init__(self, parent, title, missions=None):
        self.frame = ttk.Frame(parent)
        self.title = title
        self.missions = missions or []
