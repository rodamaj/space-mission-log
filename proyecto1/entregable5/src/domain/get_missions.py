from data.mission_parser import parse
import pprint


def get_missions(log_input):
    try:
        missions = parse(log_input)

        # TODO: remove print statement
        pprint.pprint(missions)  # print missions nicely

        return missions
    except SyntaxError as e:
        print(f"Input error: {e}")
        raise ValueError("Invalid log input") from e
