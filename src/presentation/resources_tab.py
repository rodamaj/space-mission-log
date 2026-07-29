from tkinter import ttk
from domain.get_mission_resources import get_mission_resources
from .app_tab import AppTab


class ResourcesTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Top 5 recursos utilizados", missions)
        self.__set_content()

    def __set_content(self):
        # add title section
        title_frame = ttk.Frame(self.frame)
        title_frame.pack(fill="x", padx=30, pady=(30, 0))
        title_label = ttk.Label(
            title_frame, text="Top 5 de recursos utilizados", style="Title.TLabel"
        )
        title_label.pack(anchor="w")

        # add subtitle section
        subtitle_label = ttk.Label(
            title_frame,
            text="Recursos más frecuentemente empleados en las misiones con su respectivo conteo",
            style="TLabel",
        )
        subtitle_label.pack(anchor="w", pady=(5, 0))

        # main content card
        card_frame = ttk.Frame(self.frame, style="Card.TFrame")
        card_frame.pack(fill="both", expand=True, padx=30, pady=20)

        # set the treeview with clean design
        self.resource_tree = ttk.Treeview(
            card_frame, columns=("count"), show="tree headings"
        )
        self.resource_tree.heading("#0", text="Recurso")
        self.resource_tree.heading("count", text="Ocurrencia")

        # configure columns
        self.resource_tree.column("#0", width=400, anchor="w")
        self.resource_tree.column("count", width=150, anchor="center")

        # populate with top 5 resources
        for resource, count in get_mission_resources(self.missions, 5):
            # insert mission as top-level item
            self.resource_tree.insert(
                "",
                "end",
                text=resource,
                values=(count,),
            )

        self.resource_tree.pack(side="left", fill="both", expand=True, padx=20, pady=20)
