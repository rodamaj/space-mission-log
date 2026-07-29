from .app_tab import AppTab
from tkinter import ttk
from domain.get_mission_count import get_mission_count, MissionCountCriteria


class GeneralMetricsTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Métricas generales (Extra)", missions)
        self.__set_content()

    def __set_content(self):
        # Add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))

        title_label = ttk.Label(
            title_frame, text="Métricas del Sistema", style="Title.TLabel"
        )
        title_label.pack(anchor="w")

        subtitle_label = ttk.Label(
            title_frame,
            text="Resumen estadístico de todas las operaciones registradas",
            style="TLabel",
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))

        # Main content card
        card_frame = ttk.Frame(self.frame, style="Card.TFrame")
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
        self.general_metrics_treeview.column("#0", width=300, anchor="w")
        self.general_metrics_treeview.column("valor", width=100, anchor="center")
        self.general_metrics_treeview.column("porcentaje", width=120, anchor="center")

        # Calculate real metrics from missions
        total_missions, total_rate = get_mission_count(self.missions)
        unique_users = len(set(mission.username for mission in self.missions))

        success_count, success_rate = get_mission_count(
            self.missions, MissionCountCriteria.SUCCESS
        )
        failed_count, failed_rate = get_mission_count(
            self.missions, MissionCountCriteria.FAIL
        )
        pending_count, pending_rate = get_mission_count(
            self.missions, MissionCountCriteria.PENDING
        )

        # Insert clean data without emojis
        self.general_metrics_treeview.insert(
            "", "end", text="Usuarios activos", values=(unique_users, "—")
        )
        self.general_metrics_treeview.insert(
            "",
            "end",
            text="Total de misiones",
            values=(total_missions, f"{total_rate:.1f}%"),
        )
        self.general_metrics_treeview.insert(
            "",
            "end",
            text="Misiones exitosas",
            values=(success_count, f"{success_rate:.1f}%"),
        )
        self.general_metrics_treeview.insert(
            "",
            "end",
            text="Misiones fallidas",
            values=(failed_count, f"{failed_rate:.1f}%"),
        )
        self.general_metrics_treeview.insert(
            "",
            "end",
            text="Misiones pendientes",
            values=(pending_count, f"{pending_rate:.1f}%"),
        )

        # Add summary section at bottom
        summary_frame = ttk.Frame(self.frame)
        summary_frame.pack(fill="x", padx=30, pady=(0, 30))

        efficiency = (
            "Alta" if success_rate > 70 else "Media" if success_rate > 50 else "Baja"
        )
        summary_text = f"Análisis: Tasa de éxito del {success_rate:.1f}% · Eficiencia operacional {efficiency.lower()} · Sistema estable"

        summary_label = ttk.Label(
            summary_frame,
            text=summary_text,
            background="#B9E5E8",
            foreground="#4A628A",
            font=("Segoe UI", 10, "italic"),
        )
        summary_label.pack(anchor="w")
