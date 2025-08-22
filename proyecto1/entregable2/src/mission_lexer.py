# Inspired by calclex.py example

import ply.lex as lex
from datetime import datetime

tokens = ("DATE", "TIME", "USER_TAG", "NAME_TAG", "LIST_ELEMENT", "TEXT")


def t_DATE(t):
    r"\[\d{4}-\d{2}-\d{2}\]"
    # reads a date token as a date object
    t.value = datetime.strptime(t.value[1:-1], "%Y-%m-%d").date()
    return t


def t_TIME(t):
    r"@\d{2}:\d{2}"
    # reads a time token as a time object
    t.value = datetime.strptime(t.value[1:], "%H:%M").time()
    return t


t_USER_TAG = r"Usuario:"
t_NAME_TAG = r"Misión:"
t_LIST_ELEMENT = r"- .+"
t_TEXT = r".+"
# TODO: add more tokens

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


def tokenize(text):
    lexer.input(text)
    while tok := lexer.token():
        yield tok
