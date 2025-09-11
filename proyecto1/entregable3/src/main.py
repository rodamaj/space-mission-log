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
Recursos usados:
  - Medidor TX-55
  - Terminal portátil
Resultado: false
Notas: La misión se completó sin incidentes. #biohazard

[2025-07-07]
Usuario: NovaStar
Misión: Recuperación de nodo B3
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor
Recursos usados:
  - Kit de herramientas atmosféricas
  - Manual interno: https://equipolog.dev/misiones/X25
  - URL
Resultado: Pendiente
Notas: Ruido bajo. Registro exitoso.

[2025-06-12] @14:51
Usuario: RayX
Misión: Reparación de antena satelital
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor
Recursos usados:
  - Kit de herramientas atmosféricas
  - Manual interno: https://data.obs.org/em300
  - URL
Resultado: true
Notas: Se detectó gas incoloro. Requiere análisis posterior. #configOK

[2025-07-14] @14:49
Usuario: Cypher
Misión: Carga y descarga de módulos
Objetivos:
  - Activar receptor
  - Registrar espectro EM
  - Filtrar ruido
Recursos usados:
  - Herramientas básicas
  - Manual técnico: https://docs.orbitops.com/sat/modx23
  - Ubicación: (X=-45, Y=12)
Resultado: false
Notas: Todos los pasos completados. Señal estable. #prioridadMedia

[2025-06-15] @16:35
Usuario: Phoenix
Misión: Prueba de comunicación criptografiada
Objetivos:
  - Medición de consumo
  - Registro diario
  - Envío de datos a servidor
  - MOD_T24
Recursos usados:
  - NodoX200
  - Cables, conectores
  - Protocolo: ERR_502
  - Protocolo: MOD_X23
Resultado: fail
Notas: Todos evacuaron en menos de 3 minutos. Código: MOD_X23
"""

# TODO: import actual log file

with open("bitacora_misiones_10000.txt", "r") as data:
    misiones = data.read()

parse(misiones)
