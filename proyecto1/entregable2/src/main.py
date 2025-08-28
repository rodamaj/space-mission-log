from mission_lexer import tokenize

with open("bitacora_misiones_10000.txt", "r") as data:
    misiones = data.read()

    for token in tokenize(misiones):
        print(token)
