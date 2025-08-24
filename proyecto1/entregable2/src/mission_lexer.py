# Inspired by calclex.py example

import ply.lex as lex
from datetime import datetime

tokens = (
    "DATE",          # [2025-08-04]
    "TIME",          # @14:35
    "USER_TAG",      # Usuario:
    "MISION_TAG",    # Misión:
    "GOALS_TAG",     # Objetivos:
    "RESOURCES_TAG", # Recursos usados:
    "RESULT_TAG",    # Resultado:
    "NOTES_TAG",     # Notas:
    "USERNAME",      # NeoTrek, Phoenix, etc.
    "TEXT",          # Texto libre (misiones, notas, etc.)
    "LIST_ITEM",     # - Diagnóstico general
    "RESULT",        # true, false, ok, fail, Pendiente, Fallido, Completado
    "HASHTAG",       # #urgente
    "CODE",          # ERR_402, CMD_RESTART
    "URL",           # https://docs.orbitops.com/sat/modx23
    "COMMENT",       # /* comentario */
    "COORD",         # (X=102, Y=-45)
    "LEX_ERROR"      # cualquier otro símbolo inesperado
)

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


# === Etiquetas ===
def t_USER_TAG(t):
    r"Usuario:"
    return t

def t_MISION_TAG(t):
    r"Misión:"
    return t

def t_GOALS_TAG(t):
    r"Objetivos:"
    return t

def t_RESOURCES_TAG(t):
    r"Recursos usados:"
    return t

def t_RESULT_TAG(t):
    r"Resultado:"
    return t

def t_NOTES_TAG(t):
    r"Notas:"
    return t

# actualmente esto toma palabras random como username debido a que sin el analizador
# sintactico no sabe bajo que contexto se debe tomar como texto o como usuario.
def t_USERNAME(t):
    r"[A-Za-z][A-Za-z0-9_]+"
    return t

def t_LIST_ITEM(t):
    r"-\s+[^#\n]+"
    t.value = t.value[2:].strip()  # quitar el "- "
    return t

def t_RESULT(t):
    r"(true|false|ok|fail|Pendiente|Fallido|Completado)"
    return t

def t_HASHTAG(t):
    r"\#[A-Za-z0-9_]+"
    return t

def t_CODE(t):
    r"(ERR|CMD|MOD|TEST)_[A-Z0-9]+"
    return t

def t_URL(t):
    r"https?:\/\/[^\s]+"
    return t

def t_COMMENT(t):
    r"/\*[^*]*\*+(?:[^/*][^*]*\*+)*/"
    return t

def t_COORD(t):
    r"\(X=-?\d+,\s*Y=-?\d+\)"
    return t
# text de ultimo, ya que este es el mas general y tomara todo como texto
def t_TEXT(t):
    r"[A-Za-zÁÉÍÓÚáéíóúñÑ0-9,;.:/ ]+"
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


def tokenize(text):
    lexer.input(text)
    while tok := lexer.token():
        yield tok
