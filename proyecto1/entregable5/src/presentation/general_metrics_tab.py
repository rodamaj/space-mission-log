from .app_tab import AppTab
from tkinter import ttk


class GeneralMetricsTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Métricas generales", missions)
        self.__set_content()

    def __set_content(self):
        # Add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))
        
        title_label = ttk.Label(title_frame, 
                               text="Métricas del Sistema", 
                               style='Title.TLabel')
        title_label.pack(anchor='w')
        
        subtitle_label = ttk.Label(title_frame, 
                                  text="Resumen estadístico de todas las operaciones registradas",
                                  style='TLabel')
        subtitle_label.pack(anchor='w', pady=(5, 0))
        
        # Main content card
        card_frame = ttk.Frame(self.frame, style='Card.TFrame')
        card_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        self.general_metrics_treeview = ttk.Treeview(
            card_frame, columns=("valor", "porcentaje"), show="tree headings", height=10
        )
        self.general_metrics_treeview.pack(fill="both", expand=True, padx=20, pady=20)

        # configure headings
        self.general_metrics_treeview.heading("#0", text="Métrica")
        self.general_metrics_treeview.heading("valor", text="Valor")
        self.general_metrics_treeview.heading("porcentaje", text="Porcentaje")

        # configure columns
        self.general_metrics_treeview.column("#0", width=300, anchor='w')
        self.general_metrics_treeview.column("valor", width=100, anchor='center')
        self.general_metrics_treeview.column("porcentaje", width=120, anchor='center')

        # Calculate real metrics from missions
        total_missions = len(self.missions)
        unique_users = len(set(mission.username for mission in self.missions))
        
        # Count successful missions (basic status check)
        successful = sum(1 for mission in self.missions if mission.status and mission.status.lower() in ['true', 'ok', 'completado', 'exitoso', 'success'])
        failed = sum(1 for mission in self.missions if mission.status and mission.status.lower() in ['false', 'fail', 'fallido', 'error', 'failed'])
        
        success_rate = (successful / total_missions * 100) if total_missions > 0 else 0
        fail_rate = (failed / total_missions * 100) if total_missions > 0 else 0
        
        # Insert clean data without emojis
        self.general_metrics_treeview.insert(
            "", "end", text="Usuarios activos", values=(unique_users, "—")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Total de misiones", values=(total_missions, "100.0%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Misiones exitosas", values=(successful, f"{success_rate:.1f}%")
        )
        self.general_metrics_treeview.insert(
            "", "end", text="Misiones fallidas", values=(failed, f"{fail_rate:.1f}%")
        )
        
        pending = total_missions - successful - failed
        if pending > 0:
            self.general_metrics_treeview.insert(
                "", "end", text="Misiones sin estado", values=(pending, f"{100 - success_rate - fail_rate:.1f}%")
            )
        
        # Add summary section at bottom
        summary_frame = ttk.Frame(self.frame)
        summary_frame.pack(fill="x", padx=30, pady=(0, 30))
        
        efficiency = "Alta" if success_rate > 70 else "Media" if success_rate > 50 else "Baja"
        summary_text = f"Análisis: Tasa de éxito del {success_rate:.1f}% · Eficiencia operacional {efficiency.lower()} · Sistema estable"
        
        summary_label = ttk.Label(summary_frame, 
                                 text=summary_text, 
                                 background='#B9E5E8',
                                 foreground='#4A628A',
                                 font=('Segoe UI', 10, 'italic'))
        summary_label.pack(anchor='w')
