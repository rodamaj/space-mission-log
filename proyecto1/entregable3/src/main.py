from mission_parser import parse

log_filename = "bitacora_misiones_10000.txt"
error_filename = "bitacora_misiones_5_error.txt"

with open(log_filename, "r") as data:
    misiones = data.read()
    parse(misiones)
