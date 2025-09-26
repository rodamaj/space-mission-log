from .app_tab import AppTab
from tkinter import ttk


class UsersTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Usuarios", missions)
        self.__set_content()

    def __set_content(self):
        # Add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))
        
        title_label = ttk.Label(title_frame, 
                               text="Análisis por Usuario", 
                               style='Title.TLabel')
        title_label.pack(anchor='w')
        
        subtitle_label = ttk.Label(title_frame, 
                                  text="Estadísticas detalladas y rendimiento individual",
                                  style='TLabel')
        subtitle_label.pack(anchor='w', pady=(5, 0))
        
        # Controls section
        controls_frame = ttk.Frame(self.frame, style='Card.TFrame')
        controls_frame.pack(fill="x", padx=30, pady=(20, 10))

        # Inner control frame
        control_inner = ttk.Frame(controls_frame)
        control_inner.pack(fill='x', padx=20, pady=15)

        # set label
        ttk.Label(control_inner, text="Seleccionar Usuario:", style='Subtitle.TLabel').pack(
            side="left", padx=(0, 15)
        )

        # Get real user names from missions
        unique_users = sorted(set(mission.username for mission in self.missions))
        
        # set combobox
        self.user_combobox = ttk.Combobox(
            control_inner,
            values=unique_users,
            state="readonly",
            width=25
        )
        self.user_combobox.pack(side="left", padx=(0, 15))
        if unique_users:
            self.user_combobox.set(unique_users[0])  # default to first user
        
        # Add user count info
        info_label = ttk.Label(control_inner, 
                              text=f"({len(unique_users)} usuarios registrados)",
                              foreground=self.COLOR_PRIMARY_DARK,
                              font=('Segoe UI', 9, 'bold'))
        info_label.pack(side="left")

        # set treeview frame
        tree_frame = ttk.Frame(self.frame)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=(5, 10))

        # set missions by user treeview
        self.user_treeview = ttk.Treeview(
            tree_frame, columns=("fecha", "estado"), show="headings"
        )
        self.user_treeview.heading("#1", text="Misión")
        self.user_treeview.heading("fecha", text="Fecha")
        self.user_treeview.heading("estado", text="Estado")

        # configure columns
        self.user_treeview.column("#1", width=200)
        self.user_treeview.column("fecha", width=150)
        self.user_treeview.column("estado", width=100)

        # scrollbar for user treeview
        user_scrollbar = ttk.Scrollbar(
            tree_frame, orient="vertical", command=self.user_treeview.yview
        )
        self.user_treeview.configure(yscrollcommand=user_scrollbar.set)

        # Posicionar treeview y scrollbar
        self.user_treeview.pack(side="left", fill="both", expand=True)
        user_scrollbar.pack(side="right", fill="y")
