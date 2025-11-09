from timetabling_app import TimetablingApp
from course_reader import load_courses_from_csv
from pprint import pprint
import schedule_metrics as metrics


def display_schedule(app, schedule):
    print("Mejor horario: ")

    stats = app.get_schedule_stats(schedule)
    days_schedule = metrics.get_days_schedule(schedule)

    # mostrar por dia
    for day in sorted(days_schedule.keys()):
        print(f"\n{day.upper()}:")
        slots = sorted(days_schedule[day])
        for start, end, code, gid in slots:
            print(f"  {start:02d}:00 - {end:02d}:00  |  {code} (Grupo {gid})")

    # estadisticas
    print("Estadisticas:")
    print(f"  Días de clase: {stats['days']}")
    print(f"  Huecos entre clases: {stats['gaps']}")
    print(f"  Hora promedio de inicio: {stats['avg_start_time']:.1f}:00")


def main():
    print("Generador de Horarios Universitarios")
    print("-" * 60)

    print("Cargando cursos...")
    courses = load_courses_from_csv("horarios.csv")

    app = TimetablingApp()

    while True:
        pref = input("Indique su preferencia de horario (am/pm): ").strip().lower()
        if pref in ["am", "pm"]:
            break
        print("Por favor ingresa 'am' o 'pm'")

    app.set_preference(pref)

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
        elif course in courses.keys():
            app.courses.append(courses[course])
            print(f"Curso agregado: {courses[course].name}")
        else:
            print("Lo sentimos, el curso no está registrado.")

    print("\nBuscando el mejor horario...")
    best_schedule = app.find_best_schedule()

    if best_schedule is None:
        print("\nNo se encontró ningún horario válido.")
    else:
        display_schedule(app, best_schedule)


if __name__ == "__main__":
    main()
