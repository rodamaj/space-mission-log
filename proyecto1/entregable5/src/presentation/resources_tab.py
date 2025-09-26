from .app_tab import AppTab


class ResourcesTab(AppTab):
    def __init__(self, parent, missions):
        super().__init__(parent, "Top 5 recursos utilizados", missions)
        self.__set_content()

    def __set_content(self):
        pass
