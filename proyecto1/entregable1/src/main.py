# libreria para la interfaz en python
import tkinter as tk
from tkinter import ttk
from tkinter import ttk, filedialog

## clase que contiene titulos, medidas y detalles de la interfaz basica
class MisionesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Análisis de Misiones")
        # el size inicial sera de 800x600 pero la interfaz sera responsive
        self.root.geometry("800x600")
        
        # Inicializar variables
        self.inputFile = tk.StringVar()
        
        # Crear el notebook (pestañas)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Crear las 6 pestañas
        self.create_tabs()
    
    def create_tabs(self):
        # Lista con los nombres de las pestañas
        tab_names = [
            "General",
            "Fechas y horas",
            "Usuarios", 
            "Misiones y objetivos",
            "Recursos utilizados",
            "Resultados",
            "Notas"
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
        
        # Agregar contenido específico a las pestañas
        self.setup_General()
        self.setup_misiones_fechas()
        self.setup_misiones_usuario()
    def setup_General(self):
        frame = self.tabs["General"]
        
        # Crear selector de archivo
        self.create_file_selector(frame)
        
        self.tree_metricasGeneral = ttk.Treeview(frame, columns=('valor', 'cambio'), show='tree headings', height=6)
        self.tree_metricasGeneral.pack(fill='x', padx=10, pady=(10, 5))
        
        # Configurar headers
        self.tree_metricasGeneral.heading('#0', text="Métrica")
        self.tree_metricasGeneral.heading('valor', text="Total")
        self.tree_metricasGeneral.heading('cambio', text="Porcentaje")

        # Configurar columnas (solo las que definiste en columns)
        self.tree_metricasGeneral.column('#0', width=250)
        self.tree_metricasGeneral.column('valor', width=100)
        self.tree_metricasGeneral.column('cambio', width=100)

        # Insertar datos de ejemplo
        self.tree_metricasGeneral.insert('', 'end', text="Total de usuarios", values=('FALTA', 'FALTA%'))
        self.tree_metricasGeneral.insert('', 'end', text="Total de usuarios diferentes", values=('FALTA', 'FALTA%'))
        self.tree_metricasGeneral.insert('', 'end', text="Total de misiones", values=('FALTA', 'FALTA%'))
        self.tree_metricasGeneral.insert('', 'end', text="Total de éxitos", values=('FALTA', 'FALTA%'))
        self.tree_metricasGeneral.insert('', 'end', text="Total de fracasos", values=('FALTA', 'FALTA%'))

    def create_file_selector(self, frame):
        """Crear el selector de archivo en la pestaña"""
        frameFile = ttk.Frame(frame)
        frameFile.pack(fill='x', padx=10, pady=(5, 10))

        ttk.Label(frameFile, text="Archivo:").pack(side='left')
        entryFile = ttk.Entry(frameFile, textvariable=self.inputFile, width=50)
        entryFile.pack(side='left', padx=5, fill='x', expand=True)
        btnExaminate = ttk.Button(frameFile, text="Examinar...", command=self.selectInputFile)
        btnExaminate.pack(side='right')

    def selectInputFile(self):
        """Abrir diálogo para seleccionar archivo"""
        file = filedialog.askopenfilename(
            title="Seleccione el archivo de entrada",
            filetypes=[
                ("Archivos de texto", "*.txt"),
                ("Todos los archivos", "*.*")
            ]
        )
        if file:
            self.inputFile.set(file)
            print(f"Archivo seleccionado: {file}")



        
    def setup_misiones_fechas(self):
        """Configurar contenido de la pestaña Fechas y horas"""
        frame = self.tabs["Fechas y horas"]
        
        # Crear el Treeview jerárquico
        self.tree_misiones = ttk.Treeview(frame, columns=('fecha',), show='tree headings')
        self.tree_misiones.heading('#0', text='Misión')
        self.tree_misiones.heading('fecha', text='Fecha')
        
        # Configurar columnas
        self.tree_misiones.column('#0', width=200)
        self.tree_misiones.column('fecha', width=150)
        
        # TODO(any): esto son datos de ejemplo, hace falta implementar que se lean datos del archivo
        mision_alfa = self.tree_misiones.insert('', 'end', text='Misión Alfa', values=('',))
        self.tree_misiones.insert(mision_alfa, 'end', text='Fecha 1', values=('2023-01-05',))
        self.tree_misiones.insert(mision_alfa, 'end', text='Fecha 2', values=('2023-02-10',))
        
        mision_beta = self.tree_misiones.insert('', 'end', text='Misión Beta', values=('',))
        self.tree_misiones.insert(mision_beta, 'end', text='Fecha 1', values=('2023-03-01',))
        
        self.tree_misiones.item(mision_alfa, open=True)
        self.tree_misiones.item(mision_beta, open=True)
        
        # scrollbar para la pestana fechas
        scrollbar_misiones = ttk.Scrollbar(frame, orient='vertical', command=self.tree_misiones.yview)
        self.tree_misiones.configure(yscrollcommand=scrollbar_misiones.set)
        
        # Posicionar widgets
        self.tree_misiones.pack(side='left', fill='both', expand=True, padx=(10, 0), pady=10)
        scrollbar_misiones.pack(side='right', fill='y', padx=(0, 10), pady=10)
    
    # La idea es utilizar arboles para ir mostrando las subcategorias acorde a la categoria de orden
    # superior a la que pertenecen
    def setup_misiones_usuario(self):
        """Configurar contenido de la pestaña Usuarios"""
        frame = self.tabs["Usuarios"]
        
        # Frame superior para el combobox
        top_frame = ttk.Frame(frame)
        top_frame.pack(fill='x', padx=10, pady=(10, 5))
        
        # Label y Combobox
        ttk.Label(top_frame, text="Seleccionar Usuario:").pack(side='left', padx=(0, 10))
        self.combo_usuarios = ttk.Combobox(top_frame, values=["Usuario 1", "Usuario 2", "Usuario 3"], 
                                          state="readonly", width=20)
        self.combo_usuarios.pack(side='left')
        self.combo_usuarios.set("Usuario 1")  # Valor por defecto
        
        # Frame para el Treeview
        tree_frame = ttk.Frame(frame)
        tree_frame.pack(fill='both', expand=True, padx=10, pady=(5, 10))
        
        # Treeview para mostrar misiones del usuario
        self.tree_usuario = ttk.Treeview(tree_frame, columns=('fecha', 'estado'), show='headings')
        self.tree_usuario.heading('#1', text='Misión')
        self.tree_usuario.heading('fecha', text='Fecha')
        self.tree_usuario.heading('estado', text='Estado')
        
        # Configurar columnas
        self.tree_usuario.column('#1', width=200)
        self.tree_usuario.column('fecha', width=150)
        self.tree_usuario.column('estado', width=100)
        
        # Scrollbar para el treeview de usuario
        scrollbar_usuario = ttk.Scrollbar(tree_frame, orient='vertical', command=self.tree_usuario.yview)
        self.tree_usuario.configure(yscrollcommand=scrollbar_usuario.set)
        
        # Posicionar treeview y scrollbar
        self.tree_usuario.pack(side='left', fill='both', expand=True)
        scrollbar_usuario.pack(side='right', fill='y')

def main():
    # creacion la ventana principal
    root = tk.Tk()
    
    # creacion la aplicación
    app = MisionesApp(root)
    
    # Iniciar el bucle principal
    root.mainloop()

if __name__ == "__main__":
    main()
