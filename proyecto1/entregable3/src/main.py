from mission_parser import parse

bitacora = "bitacora_misiones_10000.txt"
error = "bitacora_misiones_5_error.txt"

with open(bitacora, "r") as data:
    misiones = data.read()

parse(misiones)
