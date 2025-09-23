from .app_tab import AppTab


class FilterTab(AppTab):
    def __init__(self, parent):
        super().__init__(parent, "Filtros")
        self.__set_content()

    def __set_content(self):
        pass
