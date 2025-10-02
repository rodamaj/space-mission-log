from .app_tab import AppTab
from tkinter import ttk


class UsersTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Usuarios", missions)
        self.__set_content()

    def __set_content(self):
        # add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))

        title_label = ttk.Label(
            title_frame, text="Análisis por Usuario", style="Title.TLabel"
        )
        title_label.pack(anchor="w")

        subtitle_label = ttk.Label(
            title_frame,
            text="Estadísticas detalladas y rendimiento individual",
            style="TLabel",
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))

        # controls section
        controls_frame = ttk.Frame(self.frame, style="Card.TFrame")
        controls_frame.pack(fill="x", padx=30, pady=(20, 10))

        # inner control frame
        control_inner = ttk.Frame(controls_frame)
        control_inner.pack(fill="x", padx=20, pady=15)

        # set label
        ttk.Label(
            control_inner, text="Seleccionar usuario:", style="Subtitle.TLabel"
        ).pack(side="left", padx=(0, 15))

        # get real user names from missions
        unique_users = sorted(set(mission.username for mission in self.missions))

        # set combobox
        self.user_combobox = ttk.Combobox(
            control_inner, values=unique_users, state="readonly", width=25
        )
        self.user_combobox.pack(side="left", padx=(0, 15))
        self.user_combobox.bind("<<ComboboxSelected>>", self.on_user_selected)
        self.user_combobox.set("Usuario no seleccionado")  # default to no user selected

        # add user count info
        info_label = ttk.Label(
            control_inner,
            text=f"({len(unique_users)} usuarios registrados)",
            foreground=self.COLOR_PRIMARY_DARK,
            font=("Segoe UI", 9, "bold"),
        )
        info_label.pack(side="left")

        # set treeview frame
        tree_frame = ttk.Frame(self.frame)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        # set missions by user treeview (expandable)
        self.user_treeview = ttk.Treeview(
            tree_frame, columns=("date", "status"), show="tree headings"
        )
        self.user_treeview.heading("#0", text="Misión")
        self.user_treeview.heading("date", text="Fecha")
        self.user_treeview.heading("status", text="Estado")

        # configure columns
        self.user_treeview.column("#0", width=200)
        self.user_treeview.column("date", width=150)
        self.user_treeview.column("status", width=100)

        # scrollbar for user treeview
        user_scrollbar = ttk.Scrollbar(
            tree_frame, orient="vertical", command=self.user_treeview.yview
        )
        self.user_treeview.configure(yscrollcommand=user_scrollbar.set)

        # set treeview and scrollbar
        self.user_treeview.pack(side="left", fill="both", expand=True)
        user_scrollbar.pack(side="right", fill="y")

    def on_user_selected(self, event):
        selected_user = self.user_combobox.get()

        # clear existing entries
        for item in self.user_treeview.get_children():
            self.user_treeview.delete(item)

        # filter missions by selected user
        user_missions = [
            mission for mission in self.missions if mission.username == selected_user
        ]

        # insert missions into treeview (expandable)
        for mission in user_missions:
            date_str = mission.date.strftime("%Y-%m-%d")
            if mission.time:
                date_str += f" {mission.time.strftime('%H:%M')}"

            # parent row shows the mission, make it expandable by using the tree column (#0)
            parent_id = self.user_treeview.insert(
                "",
                "end",
                text=mission.mission_name,
                values=(date_str, mission.status),
            )

            # add objectives group
            if mission.objectives:
                obj_group_id = self.user_treeview.insert(
                    parent_id,
                    "end",
                    text="Objetivos",
                    values=("", ""),
                )

                for id, obj in enumerate(mission.objectives, start=1):
                    self.user_treeview.insert(
                        obj_group_id,
                        "end",
                        text=f"{id}. {obj}",
                        values=("", ""),
                    )

            # add resources group
            if mission.resources:
                res_group_id = self.user_treeview.insert(
                    parent_id,
                    "end",
                    text="Recursos",
                    values=("", ""),
                )

                for id, res in enumerate(mission.resources, start=1):
                    self.user_treeview.insert(
                        res_group_id,
                        "end",
                        text=f"{id}. {res}",
                        values=("", ""),
                    )
