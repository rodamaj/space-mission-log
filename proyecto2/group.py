from dataclasses import dataclass
from time_slot import TimeSlot


@dataclass
class Group:
    id: int  # 1, 2, etc.
    course_code: str  # 'ci0110', 'ma1005', etc.
    professors: list[str]  # lista de profesores
    slots: list[TimeSlot]  # L-J, K-V, etc.

    def conflicts_with(self, other: "Group") -> bool:
        if self.course_code == other.course_code:
            return True

        for slot1 in self.slots:
            for slot2 in other.slots:
                if slot1.overlaps(slot2):
                    return True

        return False
