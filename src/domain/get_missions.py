from data.mission_parser import parse


def get_missions(log_input):
    try:
        return parse(log_input)
    except SyntaxError as e:
        print(f"Input error: {e}")
        raise ValueError("Invalid log input") from e
