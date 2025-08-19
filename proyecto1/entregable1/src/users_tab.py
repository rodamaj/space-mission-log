from app_tab import AppTab
from tkinter import ttk


class UsersTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "b. Usuarios")
        self.set_content()

    def set_content(self):
        # Frame superior para el combobox
        top_frame = ttk.Frame(self.frame)
        top_frame.pack(fill="x", padx=10, pady=(10, 5))

        # Label y Combobox
        ttk.Label(top_frame, text="Seleccionar Usuario:").pack(
            side="left", padx=(0, 10)
        )
        self.combo_usuarios = ttk.Combobox(
            top_frame,
            values=["Usuario 1", "Usuario 2", "Usuario 3"],
            state="readonly",
            width=20,
        )
        self.combo_usuarios.pack(side="left")
        self.combo_usuarios.set("Usuario 1")  # Valor por defecto

        # Frame para el Treeview
        tree_frame = ttk.Frame(self.frame)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        # Treeview para mostrar misiones del usuario
        self.tree_usuario = ttk.Treeview(
            tree_frame, columns=("fecha", "estado"), show="headings"
        )
        self.tree_usuario.heading("#1", text="Misión")
        self.tree_usuario.heading("fecha", text="Fecha")
        self.tree_usuario.heading("estado", text="Estado")

        # Configurar columnas
        self.tree_usuario.column("#1", width=200)
        self.tree_usuario.column("fecha", width=150)
        self.tree_usuario.column("estado", width=100)

        # Scrollbar para el treeview de usuario
        scrollbar_usuario = ttk.Scrollbar(
            tree_frame, orient="vertical", command=self.tree_usuario.yview
        )
        self.tree_usuario.configure(yscrollcommand=scrollbar_usuario.set)

        # Posicionar treeview y scrollbar
        self.tree_usuario.pack(side="left", fill="both", expand=True)
        scrollbar_usuario.pack(side="right", fill="y")
