from group import Group
import schedule_metrics as metrics
import schedule_validator as validator

day_order = ["L", "K", "M", "J", "V", "S", "D"]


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

    def display(self) -> str:
        days_schedule = self.get_days_schedule()

        print("Mejor horario encontrado:\n")
        # mostrar por día
        for day in days_schedule.keys():
            print(f"{day.upper()}:")
            slots = sorted(days_schedule[day])
            for start, end, code, gid, professors in slots:
                time_range = f"{start:02d}:00 - {(end - 1):02d}:50"
                assigned_group = f"{code} (Grupo {gid})"
                professor_names = [professor.full_name() for professor in professors]
                assigned_professors = f"Profesor{'' if len(professors) == 1 else 'es'}: {', '.join(professor_names)}"
                print(f"  {time_range}  |  {assigned_group} - {assigned_professors}")
        print()

    def get_schedule_stats(self):
        return {
            "days": metrics.count_days(self),
            "gaps": metrics.count_gaps(self),
            "has_lunch": validator.has_lunch_break(self),
            "avg_start_time": metrics.average_start_time(self),
        }

    def display_statistics(self):
        stats = self.get_schedule_stats()

        print("Estadísticas:")
        print(f"  Días de clase: {stats['days']}")
        print(f"  Cajones entre clases: {stats['gaps']}")
        print(f"  Hora promedio de inicio: {round(stats['avg_start_time'])}:00")

    def get_days_schedule(self):
        days_schedule = {}

        for group in self.__groups:
            for slot in group.slots:
                if slot.day not in days_schedule:
                    days_schedule[slot.day] = []
                days_schedule[slot.day].append(
                    (
                        slot.start_time,
                        slot.end_time,
                        group.course_code,
                        group.id,
                        group.professors,
                    )
                )

        return {day: days_schedule[day] for day in day_order if day in days_schedule}
