from mission_parser import parse

# TODO: remove this test constant
log_file = """
[2025-06-10] @10:43
Usuario: Phoenix
Misión: Control de acceso a zona restringida
Objetivos:
  - Diagnóstico general
  - Reemplazo de componentes
  - SensorPack [CO2, temperatura, humedad]
  - Filtro de partículas
  - Batería secundaria

[2025-07-07]
Usuario: NovaStar
Misión: Recuperación de nodo B3
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor

[2025-06-12] @14:51
Usuario: RayX
Misión: Reparación de antena satelital
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor

[2025-07-14] @14:49
Usuario: Cypher
Misión: Carga y descarga de módulos
Objetivos:
  - Activar receptor
  - Registrar espectro EM
  - Filtrar ruido

[2025-06-15] @16:35
Usuario: Phoenix
Misión: Prueba de comunicación criptografiada
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor
"""

# TODO: import actual log file

parse(log_file)
