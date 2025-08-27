# Inspired by calclex.py example

import ply.lex as lex
from datetime import datetime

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
    "LIST_ITEM",  # - Diagnóstico general
    "RESULT",  # true, false, ok, fail, Pendiente, Fallido, Completado
    "HASHTAG",  # #urgente
    "CODE",  # ERR_402, CMD_RESTART
    "URL",  # https://docs.orbitops.com/sat/modx23
    "COMMENT",  # /* comentario */
    "COORD",  # (X=102, Y=-45)
    "TEXT",  # Algo de texto genérico
)


def t_DATE(t):
    r"\[\d{4}-\d{2}-\d{2}\]"
    # TODO: remove this debug line that separates missions
    print("---")
    # read as a date object
    t.value = datetime.strptime(t.value[1:-1], "%Y-%m-%d").date()
    return t


def t_TIME(t):
    r"@\d{2}:\d{2}"
    # read as a time object
    t.value = datetime.strptime(t.value[1:], "%H:%M").time()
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


# === Values ===


def t_RESULT(t):
    r"(true|false|ok|fail|Pendiente|Fallido|Completado)"
    return t


def t_HASHTAG(t):
    r"\#[A-Za-z0-9_]+"
    t.value = t.value[1:].strip()  # remove leading #
    return t


def t_CODE(t):
    r"(ERR|CMD|MOD|TEST)_[A-Z0-9]+"
    return t


def t_URL(t):
    r"https?:\/\/[^\s]+"
    return t


def t_COMMENT(t):
    r"/\*[^*]*\*+(?:[^/*][^*]*\*+)*/"
    # TODO: extract comment text
    return t


def t_COORD(t):
    r"\(X=-?\d+,\s*Y=-?\d+\)"
    # TODO: convert to tuple
    return t


def t_LIST_ITEM(t):
    # read any bullet point until the next url, hashtag, coordinate, comment, code tag, or newline
    r"-\s+.+?(?=(https?:\/\/|\#|\(|/\*|Código:|\n|$))"
    t.value = t.value[2:].strip()  # remove bullet point
    return t


def t_TEXT(t):
    # read any text until the next url, hashtag, coordinate, comment, date, list item, tag, or newline
    r".+?(?=(https?:\/\/|\#|\(|/\*|\[|\]|\-|Usuario:|Misión:|Objetivos:|Recursos\s+usados:|Resultado:|Notas:|Código:|\n|$))"
    t.value = t.value.strip()
    return t


# a string containing ignored characters (spaces and tabs)
t_ignore = " \t"


# define a rule so we can track line numbers
def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)


# error handling rule
def t_error(t):
    print("Carácter no reconocido: '%s'" % t.value[0])
    t.lexer.skip(1)


lexer = lex.lex()

with open('bitacora_misiones_10000.txt', 'r') as data:
    misiones = data.read()

def tokenize():
    lexer.input(misiones)
    while tok := lexer.token():
        yield tok
