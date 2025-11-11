from brute_force_schedule_generator import (
    BruteForceScheduleGenerator as BruteForceGenerator,
)
from course_reader import load_courses_from_csv
from statistics_generator import display_statistics


class TimetablingApp:

    def run(self):
        print("Generador de Horarios Universitarios")
        print("-" * 60)

        print("Cargando cursos...")
        all_courses = load_courses_from_csv("horarios.csv")

        # código de prueba (por facilidad)
        # TODO: borrar al hacer la entrega
        pref = "am"
        courses = []
        course_ids = [
            "EG0125",
            "CI0111",
            "CI0112",
            "MA0292",
            "MA0293",
            "EG0124",
            "CI0113",
            "CI0114",
            "CI0130",
        ]
        for id in course_ids:
            if id not in all_courses.keys():
                print(f"Curso {id} no encontrado")
                return
            else:
                courses.append(all_courses[id])

        # while True:
        #     pref = input("Indique su preferencia de horario (am/pm): ").strip().lower()
        #     if pref in ["am", "pm"]:
        #         break
        #     print("Por favor ingresa 'am' o 'pm'")

        # courses = []
        # while True:
        #     course = (
        #         input(
        #             "Ingrese el código de un curso a agregar (sin guion) o 'done' sin comillas para terminar: "
        #         )
        #         .strip()
        #         .upper()
        #     )
        #     if course == "DONE":
        #         break
        #     elif course in all_courses.keys():
        #         courses.append(all_courses[course])
        #         print(f"Curso agregado: {all_courses[course].name}")
        #     else:
        #         print("Lo sentimos, el curso no está registrado.")

        print("\nBuscando el mejor horario...")
        best_schedule = BruteForceGenerator().generate_schedule(courses, pref)

        if best_schedule is None:
            print("\nNo se encontró ningún horario válido.")
        else:
            best_schedule.display()
            display_statistics(best_schedule)
