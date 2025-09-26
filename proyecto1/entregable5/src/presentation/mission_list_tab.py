from .app_tab import AppTab
from tkinter import ttk


class MissionListTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Lista de misiones", missions)
        self.__set_content()

    def __set_content(self):
        # Add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))
        
        title_label = ttk.Label(title_frame, 
                               text="Registro de Misiones", 
                               style='Title.TLabel')
        title_label.pack(anchor='w')
        
        subtitle_label = ttk.Label(title_frame, 
                                  text="Historial completo de todas las operaciones ejecutadas",
                                  style='TLabel')
        subtitle_label.pack(anchor='w', pady=(5, 0))
        
        # Main content card
        card_frame = ttk.Frame(self.frame, style='Card.TFrame')
        card_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        # set the treeview with clean design
        self.tree_misiones = ttk.Treeview(
            card_frame, columns=("fecha", "usuario", "estado"), show="tree headings"
        )
        self.tree_misiones.heading("#0", text="Misión")
        self.tree_misiones.heading("fecha", text="Fecha")
        self.tree_misiones.heading("usuario", text="Usuario")
        self.tree_misiones.heading("estado", text="Estado")

        # configure columns
        self.tree_misiones.column("#0", width=400, anchor='w')
        self.tree_misiones.column("fecha", width=150, anchor='center')
        self.tree_misiones.column("usuario", width=120, anchor='center')
        self.tree_misiones.column("estado", width=120, anchor='center')

        # populate with real mission data
        for i, mission in enumerate(self.missions, 1):
            # format date
            fecha_str = mission.date.strftime("%Y-%m-%d") if mission.date else "N/A"
            
            # format time if available
            if mission.time:
                fecha_str += f" {mission.time.strftime('%H:%M')}"
            
            # get status or default
            estado = mission.status if mission.status else "Sin estado"
            
            # insert mission as top-level item
            mission_item = self.tree_misiones.insert(
                "", "end", 
                text=f"#{i:03d} {mission.mission_name}",
                values=(fecha_str, mission.username, estado)
            )
            
            # add objectives as children if available
            if mission.objectives:
                objectives_parent = self.tree_misiones.insert(
                    mission_item, "end",
                    text="Objetivos",
                    values=("", "", "")
                )
                for objective in mission.objectives:
                    self.tree_misiones.insert(
                        objectives_parent, "end",
                        text=f"  {objective}",
                        values=("", "", "")
                    )
            
            # add resources as children if available
            if mission.resources:
                resources_parent = self.tree_misiones.insert(
                    mission_item, "end",
                    text="Recursos",
                    values=("", "", "")
                )
                for resource in mission.resources:
                    self.tree_misiones.insert(
                        resources_parent, "end",
                        text=f"  {resource}",
                        values=("", "", "")
                    )

        # a scrollbar for this tab
        scrollbar_misiones = ttk.Scrollbar(
            card_frame, orient="vertical", command=self.tree_misiones.yview
        )
        self.tree_misiones.configure(yscrollcommand=scrollbar_misiones.set)

        # position widgets
        self.tree_misiones.pack(
            side="left", fill="both", expand=True, padx=20, pady=20
        )
        scrollbar_misiones.pack(side="right", fill="y", padx=(0, 20), pady=20)
        
        # Add footer with clean summary
        footer_frame = ttk.Frame(self.frame)
        footer_frame.pack(fill="x", padx=30, pady=(0, 30))
        
        footer_label = ttk.Label(footer_frame, 
                               text=f"Mostrando {len(self.missions)} misiones registradas · Expandir elementos para ver detalles completos",
                               background='#B9E5E8',
                               foreground='#4A628A',
                               font=('Segoe UI', 11, 'bold'))
        footer_label.pack(anchor='w')
