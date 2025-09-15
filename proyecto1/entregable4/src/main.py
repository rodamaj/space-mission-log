from mission_parser import parse

data = """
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
Recursos usados:
  - NodoX200
  - Cables, conectores
  - Protocolo: ERR_502
Resultado: fail
Notas: Problemas con el módulo ERR_502 durante la operación. Código: ERR_401

[2025-05-07] @14:31
Usuario: Vortex
Misión: Recuperación de nodo B3
Objetivos:
  - Acceder al panel de control
  - Ejecutar diagnóstico
Recursos usados:
  - Medidor TX-55
  - Terminal portátil
Resultado: Fallido
Notas: Revisar estado de batería en almacén. /* Mantener seguimiento semanal */ #configOK Código: CMD_RESTART

[2025-06-14]
Usuario: Falcon
Misión: Exploración subterránea en caverna 4B
Objetivos:
  - Patrullaje
  - Registro visual
  - Informe en línea
Recursos usados:
  - Receptor EM300
  - Filtro tipo ZETA
  - Coordenadas: (X=-16, Y=68)
Resultado: fail
Notas: Error en el envío. Se intentará más tarde.

[2025-07-21] @12:45
Usuario: Shadow
Misión: Actualización del sistema operativo
Objetivos:
  - Ingreso a la caverna
  - Mapeo del entorno
  - Recolección de muestras
Recursos usados:
  - DronX-3
  - Cámara térmica
  - Coordenadas: (X=112, Y=-12)
Resultado: true
Notas: La misión se completó sin incidentes. #urgente

[2025-05-03] @13:17
Usuario: Blaze
Misión: Supervisión de nodo energético
Objetivos:
  - Acceder al panel de control
  - Ejecutar diagnóstico
Recursos usados:
  - Terminal de comunicación
  - Antena de largo alcance
Resultado: Completado
Notas: Error en el envío. Se intentará más tarde. Código: TEST_OK

[2025-08-01] @06:01
Usuario: Kappa9
Misión: Carga y descarga de módulos
Objetivos:
  - Ingreso a la caverna
  - Mapeo del entorno
  - Recolección de muestras
Recursos usados:
  - Software de monitoreo
  - Actualización de firmware
Resultado: Fallido
Notas: Sensor de temperatura falló en instalación. #biohazard

[2025-05-22] @04:39
Usuario: Shadow
Misión: Inspección de la red de datos
Objetivos:
  - Simulación de emergencia
  - Activación de alarmas
  - Evaluación de tiempos de respuesta
Recursos usados:
  - DronX-3
  - Cámara térmica
  - Coordenadas: (X=-27, Y=54)
Resultado: fail
Notas: La misión se completó sin incidentes. Código: MOD_YZ1

[2025-07-22] @02:53
Usuario: Drake
Misión: Monitoreo de actividad sísmica
Objetivos:
  - Acceder al panel de control
  - Ejecutar diagnóstico
Recursos usados:
  - Lámpara LED
  - Cámara 360º
  - Coordenadas: (X=79, Y=-100)
Resultado: false
Notas: Todos los pasos completados. Señal estable. #prioridadAlta Código: MOD_X23
"""

parse(data)
