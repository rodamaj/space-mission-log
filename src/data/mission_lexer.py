# Inspired by calclex.py example

import ply.lex as lex
from datetime import datetime

# "TOKEN_NAME", # example
tokens = (
    "DATE",  # [2025-08-04]
    "TIME",  # @14:35
    "USER_TAG",  # Usuario:
    "MISSION_NAME_TAG",  # Misión:
    "GOALS_TAG",  # Objetivos:
    "RESOURCES_TAG",  # Recursos usados:
    "RESULT_TAG",  # Resultado:
    "NOTES_TAG",  # Notas:
    "CODE_TAG",  # Código:
    "URL_TAG",  # Manual interno:
    "COORD_TAG",  # Coordenadas:
    "BULLET",  # -
    "RESULT",  # true, false, ok, fail, Pendiente, Fallido, Completado
    "HASHTAG",  # #urgente
    "CODE",  # ERR_402, CMD_RESTART
    "URL",  # https://docs.orbitops.com/sat/modx23
    "COMMENT",  # /* comentario */
    "COORD",  # (X=102, Y=-45)
    "SENTENCE",  # Una oración termina con punto.
    "TEXT",  # Algo de texto genérico
)

# === Standalone values ===


def t_DATE(t):
    r"\[\d{4}-(0\d|1[0-2])-(0\d|[1-2]\d|3[0-1])\]"
    date_str = t.value[1:-1]  # remove brackets
    t.value = datetime.strptime(date_str, "%Y-%m-%d").date()  # convert to date object
    return t


def t_TIME(t):
    r"@\d{2}:\d{2}"
    time_str = t.value[1:]  # remove leading @
    t.value = datetime.strptime(time_str, "%H:%M").time()  # convert to time object
    return t


# === Tags ===


def t_USER_TAG(t):
    r"Usuario:"
    return t


def t_MISSION_NAME_TAG(t):
    r"Misión:"
    return t


def t_GOALS_TAG(t):
    r"Objetivos:"
    return t


def t_RESOURCES_TAG(t):
    r"Recursos\s+usados:"
    return t


def t_RESULT_TAG(t):
    r"Resultado:"
    return t


def t_NOTES_TAG(t):
    r"Notas:"
    return t


def t_CODE_TAG(t):
    r"Código:"
    return t


def t_URL_TAG(t):
    r"(Manual\s+interno:)|(Manual\s+técnico:)"
    return t


def t_COORD_TAG(t):
    r"(Coordenadas:)|(Ubicación:)"
    return t


# === Tag values ===


def t_BULLET(t):
    r"-\s+"
    return t


def t_RESULT(t):
    r"(true)|(false)|(ok)|(fail)|(Pendiente)|(Fallido)|(Completado)"
    return t


def t_HASHTAG(t):
    r"\#[A-Za-z0-9_]+"
    t.value = t.value[1:].strip()  # remove leading #
    return t


def t_CODE(t):
    r"((ERR)|(CMD)|(MOD)|(TEST))(_[A-Z0-9]+)+"
    return t


def t_URL(t):
    r"https?:\/\/[^\s]+\.[^\s]+"
    return t


def t_COMMENT(t):
    r"/\*.*\*/"
    t.value = t.value[2:-2].strip()  # remove leading /* and trailing */
    return t


def t_COORD(t):
    r"\(X=-?\d+,\s*Y=-?\d+\)"
    coord_str = (
        t.value.strip("() ").replace("X=", "").replace("Y=", "")
    )  # remove ( ) and labels
    x, y = coord_str.split(",")
    t.value = (float(x), float(y))
    return t


def t_SENTENCE(t):
    r".+?\."
    t.value = t.value[:-1].strip()  # remove trailing .
    return t


t_TEXT = r".+"


# === Lexer defaults ===


# a string containing ignored characters (spaces and tabs)
t_ignore = " \t"


# define a rule so we can track line numbers
def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)


# error handling rule
def t_error(t):
    print("Unknown character: '%s'" % t.value[0])
    t.lexer.skip(1)


# === Lexer initialization ===


lexer = lex.lex()
