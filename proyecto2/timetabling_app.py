from course import Course
from schedule import Schedule
import schedule_metrics as metrics
import schedule_validator as validator
import brute_force_generator as generator


class TimetablingApp:

    def __init__(self):
        self.preference = None  # 'am' o 'pm'
        self.courses = []

    def set_preference(self, preference):
        self.preference = preference.lower()

    def find_best_schedule(self):
        return generator.find_best_schedule(self.courses, self.preference)

    def get_schedule_stats(self, schedule):
        return {
            "days": metrics.count_days(schedule),
            "gaps": metrics.count_gaps(schedule),
            "has_lunch": validator.has_lunch_break(schedule),
            "avg_start_time": metrics.average_start_time(schedule),
        }

    def run(self):
        pass
