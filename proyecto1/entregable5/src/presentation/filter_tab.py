from .app_tab import AppTab
import tkinter as tk
from tkinter import ttk
from domain.get_mission_filter import get_mission_filter

class FilterTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Filtros", missions)
        self.filtered = missions
        self.__set_content()

    def __set_content(self):
        header_frame = ttk.Frame(self.frame)
        header_frame.pack(fill="x", padx=30, pady=(20, 5))

        title_label = ttk.Label(header_frame, text="Filtrar Misiones", style="Title.TLabel")
        title_label.pack(anchor="w")

        subtitle_label = ttk.Label(
            header_frame,
            text="Filtra las misiones por usuario, misión, objetivo o recurso",
            style="TLabel"
        )
        subtitle_label.pack(anchor="w", pady=(5, 15))

        filter_frame = ttk.Frame(header_frame)
        filter_frame.pack(fill="x", pady=5)

        # Variables de filtros
        self.username_var = tk.StringVar()
        self.mission_name_var = tk.StringVar()
        self.objective_var = tk.StringVar()
        self.resource_var = tk.StringVar()

        # Valores iniciales
        self.all_usernames = sorted({m.username for m in self.missions})
        self.all_mission_names = sorted({m.mission_name for m in self.missions})
        self.all_objectives = sorted({obj for m in self.missions for obj in m.objectives})
        self.all_resources = sorted({res for m in self.missions for res in m.resources})

        # Función para crear Combobox con ancho fijo
        def create_combobox(parent, variable, values, width=12):
            cb = ttk.Combobox(parent, textvariable=variable, values=[""] + values, state="readonly", width=width)
            cb.pack(side="left", padx=5)
            return cb

        # Crear filtros
        self.username_cb = create_combobox(filter_frame, self.username_var, self.all_usernames, width=12)
        self.mission_name_cb = create_combobox(filter_frame, self.mission_name_var, self.all_mission_names, width=32)
        self.objective_cb = create_combobox(filter_frame, self.objective_var, self.all_objectives, width=32)
        self.resource_cb = create_combobox(filter_frame, self.resource_var, self.all_resources, width=30)

        # Botón Filtrar
        apply_btn = ttk.Button(filter_frame, text="Filtrar", command=self.apply_filters)
        apply_btn.pack(side="left", padx=5)

        card_frame = ttk.Frame(self.frame, style="Card.TFrame")
        card_frame.pack(fill="both", expand=True, padx=30, pady=20)

        # Treeview para resultados
        self.result_tree = ttk.Treeview(card_frame, columns=("date", "time", "status", "notes"), show="headings")
        self.result_tree.heading("date", text="Fecha")
        self.result_tree.heading("time", text="Hora")
        self.result_tree.heading("status", text="Resultado")
        self.result_tree.heading("notes", text="Notas")

        # Configurar columnas
        self.result_tree.column("date", width=100, anchor="center")
        self.result_tree.column("time", width=60, anchor="center")
        self.result_tree.column("status", width=100, anchor="center")
        self.result_tree.column("notes", width=400, anchor="w")

        self.result_tree.pack(fill="both", expand=True, pady=10)

        # Inicializar filtros encadenados
        self.update_options()

        # Detectar cambios para filtros dependientes
        self.username_var.trace_add("write", lambda *args: self.update_options())
        self.mission_name_var.trace_add("write", lambda *args: self.update_options())
        self.objective_var.trace_add("write", lambda *args: self.update_options())
        self.resource_var.trace_add("write", lambda *args: self.update_options())

    def update_options(self):
        username = self.username_var.get() or None
        mission_name = self.mission_name_var.get() or None
        objective = [self.objective_var.get()] if self.objective_var.get() else None
        resource = [self.resource_var.get()] if self.resource_var.get() else None

        filtered = get_mission_filter(
            self.missions,
            username=username,
            mission_name=mission_name,
            objectives=objective,
            resources=resource
        )

        # Actualizar opciones de los Combobox según filtrado
        self.username_cb["values"] = [""] + sorted({m.username for m in filtered})
        self.mission_name_cb["values"] = [""] + sorted({m.mission_name for m in filtered})
        self.objective_cb["values"] = [""] + sorted({obj for m in filtered for obj in m.objectives})
        self.resource_cb["values"] = [""] + sorted({res for m in filtered for res in m.resources})

    def apply_filters(self):
        username = self.username_var.get() or None
        mission_name = self.mission_name_var.get() or None
        objective = [self.objective_var.get()] if self.objective_var.get() else None
        resource = [self.resource_var.get()] if self.resource_var.get() else None

        self.filtered = get_mission_filter(
            self.missions,
            username=username,
            mission_name=mission_name,
            objectives=objective,
            resources=resource
        )

        # Limpiar Treeview
        for row in self.result_tree.get_children():
            self.result_tree.delete(row)

        # Agregar filas
        for m in self.filtered:
            time_str = m.time.strftime("%H:%M") if m.time else "N/A"
            self.result_tree.insert("", "end", values=(m.date, time_str, m.status, m.notes))