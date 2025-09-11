from mission_parser import parse

bitacora = "bitacora_misiones_10000.txt"
error = "bitacora_misiones_5_error.txt"

with open(error, "r") as data:
    misiones = data.read()

parse(misiones)
