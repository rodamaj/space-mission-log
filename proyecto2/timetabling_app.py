import brute_force_generator as generator
from course_reader import load_courses_from_csv


class TimetablingApp:

    def run(self):
        print("Generador de Horarios Universitarios")
        print("-" * 60)

        print("Cargando cursos...")
        all_courses = load_courses_from_csv("horarios.csv")

        while True:
            pref = input("Indique su preferencia de horario (am/pm): ").strip().lower()
            if pref in ["am", "pm"]:
                break
            print("Por favor ingresa 'am' o 'pm'")

        courses = []
        while True:
            course = (
                input(
                    "Ingrese el código de un curso a agregar (sin guion) o 'done' sin comillas para terminar: "
                )
                .strip()
                .upper()
            )
            if course == "DONE":
                break
            elif course in all_courses.keys():
                courses.append(all_courses[course])
                print(f"Curso agregado: {all_courses[course].name}")
            else:
                print("Lo sentimos, el curso no está registrado.")

        print("\nBuscando el mejor horario...")
        best_schedule = generator.find_best_schedule(courses, pref)

        if best_schedule is None:
            print("\nNo se encontró ningún horario válido.")
        else:
            best_schedule.display()
            best_schedule.display_statistics()
