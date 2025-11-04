from group import Group


class Schedule:
    def __init__(self):
        self.__groups = []

    @property
    def groups(self):
        return self.__groups

    def add_group(self, group: Group) -> bool:
        for existing_group in self.__groups:
            if existing_group.conflicts_with(group):
                return False

        self.__groups.append(group)
        return True

    def remove_group(self, group: Group) -> bool:
        if group in self.__groups:
            self.__groups.remove(group)
            return True
        return False
