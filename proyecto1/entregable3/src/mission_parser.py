# Inspired by calculadora.py example

from mission_lexer import tokens, lexer
import ply.yacc as yacc


# initial production
def p_log_file(p):
    "log_file : mission_list"
    print("Log file parsed")


def p_mission_list_empty(p):
    "mission_list : empty"
    pass


def p_mission_list_populated(p):
    "mission_list : mission mission_list"
    pass


def p_mission(p):
    "mission : datetime_line user_line mission_name_line goals_section"
    # TODO: remove this print statement once the actual file is read
    print("Mission parsed")


def p_datetime_line_no_time(p):
    "datetime_line : DATE"
    pass


def p_datetime_line_with_time(p):
    "datetime_line : DATE TIME"
    pass


def p_user_line(p):
    "user_line : USER_TAG TEXT"
    pass


def p_mission_name_line(p):
    "mission_name_line : MISSION_NAME_TAG TEXT"
    pass


def p_goals_section(p):
    "goals_section : GOALS_TAG goal_list"
    pass


def p_goal_list_empty(p):
    "goal_list : empty"
    pass


def p_goal_list_populated(p):
    "goal_list : goal goal_list"
    pass


def p_goal(p):
    "goal : BULLET TEXT"
    pass


# TODO: add the rest of the grammar rules


# empty production
def p_empty(p):
    "empty :"
    pass


# error production
def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}'")
    else:
        print("Syntax error at EOF")


parser = yacc.yacc(debug=True)


def parse(log_file):
    parser.parse(log_file, lexer=lexer)
