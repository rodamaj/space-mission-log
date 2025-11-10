from abc import ABC, abstractmethod


class ScheduleGenerator(ABC):

    @abstractmethod
    def generate_schedule(self, courses, preference=None):
        """Generates and returns a schedule based on the given courses and preferences."""
        pass
