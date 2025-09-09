# Inspired by calculadora.py example

from mission_lexer import tokens, lexer
import ply.yacc as yacc


# === Initial production ===


def p_log_file(p):
    "log_file : mission_list"
    print("Log file parsed")


# === Mission productions ===


def p_mission_list_empty(p):
    "mission_list : empty"
    pass


def p_mission_list_populated(p):
    "mission_list : mission mission_list"
    pass


def p_mission(p):
    "mission : datetime_line user_line mission_name_line goals_section resources_section result_line notes_line"
    # TODO: remove this print statement once the actual file is read
    print("Mission parsed")


# === Datetime productions ===


def p_datetime_line_no_time(p):
    "datetime_line : DATE"
    pass


def p_datetime_line_with_time(p):
    "datetime_line : DATE TIME"
    pass


# === User productions ===


def p_user_line(p):
    "user_line : USER_TAG TEXT"
    pass


# === Mission name productions ===


def p_mission_name_line(p):
    "mission_name_line : MISSION_NAME_TAG TEXT"
    pass


# === Goal productions ===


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


# === Resource productions ===


def p_resources_section(p):
    """resources_section : RESOURCES_TAG resource_list
    | empty
    """
    pass


def p_resource_list_empty(p):
    "resource_list : empty"
    pass


def p_resource_list_populated(p):
    "resource_list : resource resource_list"
    pass


def p_resource(p):
    "resource : BULLET resource_content"
    pass


def p_resource_content_text(p):
    "resource_content : TEXT"
    pass


def p_resource_content_url(p):
    "resource_content : URL_TAG URL"
    pass


def p_resource_content_coord(p):
    "resource_content : COORD_TAG COORD"
    pass


# === Result productions ===


def p_result_line(p):
    """result_line : RESULT_TAG RESULT
    | empty
    """
    pass


# === Notes productions ===


def p_notes_line(p):
    """notes_line : NOTES_TAG notes
    | empty
    """
    pass


def p_notes_populated(p):
    "notes : notes_item notes"
    pass


def p_notes_empty(p):
    "notes : empty"
    pass


def p_notes_item_sentence(p):
    "notes_item : SENTENCE"
    pass


def p_notes_item_comment(p):
    "notes_item : COMMENT"
    pass


def p_notes_item_hashtag(p):
    "notes_item : HASHTAG"
    pass


def p_notes_item_code_phrase(p):
    "notes_item : code_phrase"
    pass


# === Code productions ===


def p_code_phrase(p):
    "code_phrase : CODE_TAG CODE"
    pass


# === Parser productions ===


def p_empty(p):
    "empty :"
    pass


def p_error(p):
    if p:
        print(f"Syntax error at '{p.value}'")
    else:
        print("Syntax error at EOF")


# === Parser initialization ===


parser = yacc.yacc(debug=True)


def parse(log_file):
    parser.parse(log_file, lexer=lexer)
