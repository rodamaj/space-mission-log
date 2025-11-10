from professor import Professor
from time_slot import TimeSlot
from course import Course
from group import Group
import csv
from typing import Dict


def parse_time_slot(text: str) -> TimeSlot:
    """
    Recibe algo como: 'L 10-12' y devuelve un TimeSlot(day='L', start=10, end=12)
    """

    text = text.strip()
    day, hours = text.split(maxsplit=1)
    start, end = hours.split("-")
    return TimeSlot(day=day, start_time=int(start), end_time=int(end))


def load_courses_from_csv(path: str) -> Dict[str, Course]:
    courses: Dict[str, Course] = {}

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            course_name = row["Curso"].strip()
            code = row["Sigla"].strip()
            group_number = row["Grupo"].strip()
            professors = row["Profesor"].strip().split(";")
            timeslots_raw = row["Horario"].strip()

            # puede haber varios horarios separados por ;
            timeslots = []
            if timeslots_raw:
                for part in timeslots_raw.split(";"):
                    part = part.strip()
                    if part:
                        timeslots.append(parse_time_slot(part))

            # crea el curso si no existe
            if code not in courses:
                courses[code] = Course(name=course_name, code=code, groups=[])

            # crea el grupo y lo mete en el curso
            group = Group(
                id=group_number,
                course_code=code,
                professors=[
                    Professor(
                        last_name=p.split()[0], first_name=" ".join(p.split()[1:])
                    )
                    for p in professors
                ],
                slots=timeslots,
            )
            courses[code].groups.append(group)

    return courses
