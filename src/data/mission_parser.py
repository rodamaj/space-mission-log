# Inspired by calculadora.py example

from .mission_lexer import tokens, lexer
import ply.yacc as yacc
from domain.mission import Mission

# === Initial production ===


def p_log_file(p):
    "log_file : mission_list"
    p[0] = p[1]  # make the list the initial production value
    print("Log input parsed")


# === Mission productions ===


def p_mission_list_empty(p):
    "mission_list : empty"
    p[0] = []  # pass an empty list up


def p_mission_list_populated(p):
    "mission_list : mission mission_list"
    p[0] = [p[1]] + p[2]  # build the list of missions


def p_mission(p):
    "mission : datetime_line user_line mission_name_line goals_section resources_section result_line notes_line"

    p[0] = Mission(
        date=p[1][0],  # extract date from tuple (date, time)
        time=p[1][1],  # extract time from tuple (date, time)
        username=p[2],  # extract username
        mission_name=p[3],  # extract mission name
        objectives=p[4],  # extract objectives list from goals_section
        resources=[
            str(resource[0]) for resource in p[5][0]
        ],  # extract resources as strings
        urls=p[5][1],  # extract URL list
        coordinates=p[5][2],  # extract coordinate list
        status=p[6],  # extract status from result_line
        notes=". ".join([str(notes[0]) for notes in p[7][0]])
        + ".",  # extract note string from notes_line
        comments=p[7][1],  # extract comments from notes
        tags=p[7][2],  # extract hashtags from notes
        codes=p[7][3],  # extract codes from notes
    )


# === Datetime productions ===


def p_datetime_line_no_time(p):
    "datetime_line : DATE"
    p[0] = (p[1], None)  # pass a tuple (date, None) up when no time is provided


def p_datetime_line_with_time(p):
    "datetime_line : DATE TIME"
    p[0] = (p[1], p[2])  # pass a tuple (date, time) up


# === User productions ===


def p_user_line(p):
    "user_line : USER_TAG TEXT"
    p[0] = p[2]  # pass the username up only


# === Mission name productions ===


def p_mission_name_line(p):
    "mission_name_line : MISSION_NAME_TAG TEXT"
    p[0] = p[2]  # pass the mission name up only


# === Goal productions ===


def p_goals_section(p):
    "goals_section : GOALS_TAG goal_list"
    p[0] = p[2]  # pass the goal list up


def p_goal_list_single(p):
    "goal_list : goal"
    p[0] = [p[1]]  # pass single goal in a list up


def p_goal_list_multiple(p):
    "goal_list : goal goal_list"
    p[0] = [p[1]] + p[2]  # build the list of goals


def p_goal_text(p):
    "goal : BULLET TEXT"
    p[0] = p[2]  # pass the goal text up


def p_goal_code(p):
    "goal : BULLET CODE"
    p[0] = p[2]  # pass the goal code up


# === Resource productions ===


def p_resources_section(p):
    "resources_section : RESOURCES_TAG resource_list"
    p[0] = p[2]  # pass the list of resources up


def p_resource_list_empty(p):
    "resource_list : empty"
    p[0] = ([], [], [])  # pass tuple of empty lists up


def p_resource_list_populated(p):
    "resource_list : resource resource_list"
    resource_list = [p[1]] + p[2][0]  # build the list of resources

    url_list = [
        resource[0] for resource in resource_list if resource[1] == "url"
    ]  # URLs only
    coord_list = [
        resource[0] for resource in resource_list if resource[1] == "coord"
    ]  # coordinates only

    p[0] = (
        resource_list,
        url_list,
        coord_list,
    )  # pass tuple of categorized lists up


def p_resource(p):
    "resource : BULLET resource_content"
    p[0] = p[2]  # pass the content of the resource up


def p_resource_content_text(p):
    "resource_content : TEXT"
    p[0] = (
        p[1],
        "text",
    )  # pass a tuple (text, "text") up, since we need to identify the resource type later


def p_resource_content_url(p):
    "resource_content : URL_TAG URL"
    p[0] = (
        p[2],
        "url",
    )  # pass a tuple (url, "url") up


def p_resource_content_coord(p):
    "resource_content : COORD_TAG COORD"
    p[0] = (
        p[2],
        "coord",
    )  # pass a tuple (coord, "coord") up


# === Result productions ===


def p_result_line(p):
    "result_line : RESULT_TAG RESULT"
    p[0] = p[2]  # pass the result status up


# === Notes productions ===


def p_notes_line(p):
    "notes_line : NOTES_TAG notes"
    p[0] = p[2]  # pass the notes list up


def p_notes_empty(p):
    "notes : empty"
    p[0] = ([], [], [], [])  # pass empty list up


def p_notes_populated(p):
    "notes : notes_item notes"
    note_list = [p[1]] + p[2][0]  # build the list of notes

    comment_list = [
        note_item[0] for note_item in note_list if note_item[1] == "comment"
    ]  # comments only
    tag_list = [
        note_item[0] for note_item in note_list if note_item[1] == "hashtag"
    ]  # hashtags only
    code_list = [
        note_item[0] for note_item in note_list if note_item[1] == "code"
    ]  # codes only

    p[0] = (
        note_list,
        comment_list,
        tag_list,
        code_list,
    )  # pass tuple of categorized notes up


def p_notes_item_sentence(p):
    "notes_item : SENTENCE"
    p[0] = (p[1], "sentence")  # pass a tuple (sentence, "sentence") up


def p_notes_item_comment(p):
    "notes_item : COMMENT"
    p[0] = (p[1], "comment")  # pass a tuple (comment, "comment") up


def p_notes_item_hashtag(p):
    "notes_item : HASHTAG"
    p[0] = (p[1], "hashtag")  # pass a tuple (hashtag, "hashtag") up


def p_notes_item_code_phrase(p):
    "notes_item : code_phrase"
    p[0] = (p[1], "code")  # pass a tuple (code, "code") up


# === Code productions ===


def p_code_phrase(p):
    "code_phrase : CODE_TAG CODE"
    p[0] = p[2]  # pass the full code phrase


# === Parser productions ===


def p_empty(p):
    "empty :"
    pass


def p_error(p):
    if p:
        try:
            msg = f"Syntax error at '{p.value}', pos '{p.lineno}', type '{p.type}'"
        except Exception:
            msg = "Syntax error at an unknown token"
        # accumulate for a summary exception after parsing completes
        if not hasattr(parser, "error_list"):
            parser.error_list = []
        parser.error_list.append(msg)

        # tell ply we've handled the error; continue using global yacc state
        parser.errok()

    else:
        msg = "Syntax error at EOF"
        if not hasattr(parser, "error_list"):
            parser.error_list = []
        parser.error_list.append(msg)


# === Parser initialization ===


parser = yacc.yacc(debug=True)


def parse(log_input):
    # reset error accumulator for this run
    parser.error_list = []
    result = parser.parse(log_input, lexer=lexer, tracking=True)

    if getattr(parser, "error_list", []):
        # summarize all errors after completing the parse
        raise SyntaxError(
            "Parsing finished with errors:\n" + "\n".join(parser.error_list)
        )
    return result
