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

        title_label = ttk.Label(
            title_frame, text="Registro de Misiones", style="Title.TLabel"
        )
        title_label.pack(anchor="w")

        subtitle_label = ttk.Label(
            title_frame,
            text="Historial completo de todas las operaciones ejecutadas",
            style="TLabel",
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))

        # Main content card
        card_frame = ttk.Frame(self.frame, style="Card.TFrame")
        card_frame.pack(fill="both", expand=True, padx=30, pady=20)

        # set the treeview with clean design
        self.mission_tree = ttk.Treeview(
            card_frame, columns=("fecha", "usuario", "estado"), show="tree headings"
        )
        self.mission_tree.heading("#0", text="Misión")
        self.mission_tree.heading("fecha", text="Fecha")
        self.mission_tree.heading("usuario", text="Usuario")
        self.mission_tree.heading("estado", text="Estado")

        # configure columns
        self.mission_tree.column("#0", width=400, anchor="w")
        self.mission_tree.column("fecha", width=150, anchor="center")
        self.mission_tree.column("usuario", width=120, anchor="center")
        self.mission_tree.column("estado", width=120, anchor="center")

        # Group missions by name to avoid repetition
        mission_groups = {}
        for mission in self.missions:
            mission_name = mission.mission_name
            if mission_name not in mission_groups:
                mission_groups[mission_name] = {
                    'executions': [],  # List of executions with date and result
                    'users': set()
                }
            
            group = mission_groups[mission_name]
            
            # Format date with time if available
            date_str = mission.date.strftime("%Y-%m-%d") if mission.date else "N/A"
            if mission.time:
                date_str += f" {mission.time.strftime('%H:%M')}"
            
            # get status exactly as parsed - all status values are distinct
            # Possible values from lexer: true, false, ok, fail, Pendiente, Fallido, Completado
            # ALL are treated as completely different values
            status = mission.status if mission.status else "Sin estado"
            
            # Add execution with date and result
            group['executions'].append({
                'date': date_str,
                'result': status,
                'user': mission.username
            })
            group['users'].add(mission.username)

        # populate with grouped mission data (no repetition)
        for i, (mission_name, group) in enumerate(mission_groups.items(), 1):
            users_str = ", ".join(sorted(group['users']))
            
            # insert mission as top-level item
            mission_item = self.mission_tree.insert(
                "",
                "end",
                text=f"#{i:03d} {mission_name}",
                values=("", users_str, f"{len(group['executions'])} ejecuciones"),
            )

            # add executions as sublista - fechas con sus respectivos resultados
            if group['executions']:
                for execution in group['executions']:
                    self.mission_tree.insert(
                        mission_item,
                        "end",
                        text=f"  {execution['date']}",
                        values=("", execution['user'], execution['result']),
                    )

            # add objectives as children if available
            if mission.objectives:
                objectives_parent = self.mission_tree.insert(
                    mission_item, "end", text="Objetivos", values=("", "", "")
                )
                for objective in mission.objectives:
                    self.mission_tree.insert(
                        objectives_parent,
                        "end",
                        text=f"  {objective}",
                        values=("", "", ""),
                    )

            # add resources as children if available
            if mission.resources:
                resources_parent = self.mission_tree.insert(
                    mission_item, "end", text="Recursos", values=("", "", "")
                )
                for resource in mission.resources:
                    self.mission_tree.insert(
                        resources_parent,
                        "end",
                        text=f"  {resource}",
                        values=("", "", ""),
                    )

        # a scrollbar for this tab
        scrollbar = ttk.Scrollbar(
            card_frame, orient="vertical", command=self.mission_tree.yview
        )
        self.mission_tree.configure(yscrollcommand=scrollbar.set)

        # position widgets
        self.mission_tree.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        scrollbar.pack(side="right", fill="y", padx=(0, 20), pady=20)

        # Add footer with clean summary
        footer_frame = ttk.Frame(self.frame)
        footer_frame.pack(fill="x", padx=30, pady=(0, 30))

        footer_label = ttk.Label(
            footer_frame,
            text=f"Mostrando {len(self.missions)} misiones registradas · Expandir elementos para ver detalles completos",
            background="#B9E5E8",
            foreground="#4A628A",
            font=("Segoe UI", 11, "bold"),
        )
        footer_label.pack(anchor="w")
