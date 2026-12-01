# ==============================================================================
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 5: Control de Horas Laborales y Clasificación de Jornada
# Estudiante: Cristian Steven Acosta Malaver
# Grupo: 213022_861
# ==============================================================================

# Constante para el umbral de sobretiempo semanal
UMBRAL_SOBRETIEMPO = 40

# Matriz con los datos de los 4 recursos
# Formato por fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
MATRIZ_HORAS_EQUIPO = [
    ["Carlos Ruiz", 8, 8, 9, 8, 8],   # Total: 41 horas -> Sobretiempo
    ["Laura Gómez", 8, 8, 8, 8, 7],   # Total: 39 horas -> Horario estándar
    ["Andrés López", 9, 9, 9, 9, 8],  # Total: 44 horas -> Sobretiempo
    ["Sofía Castro", 8, 7, 8, 8, 8]   # Total: 39 horas -> Horario estándar
]


def calcular_y_clasificar_jornada(registro_recurso):
    """
    Calcula el total de horas semanales trabajadas por un recurso y clasifica
    su jornada laboral en 'Sobretiempo' o 'Horario estándar'.

    Parámetros:
        registro_recurso (list): Fila con [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (nombre, total_horas, clasificacion)
    """
    nombre = registro_recurso[0]
    # Extraer las horas trabajadas de Lunes a Viernes (índices del 1 al 5)
    horas_diarias = registro_recurso[1:]
    total_horas = sum(horas_diarias)

    # Lógica de negocio: evaluar el umbral de 40 horas
    if total_horas > UMBRAL_SOBRETIEMPO:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def generar_informe_jornadas(matriz_equipo):
    """
    Recorre la matriz de datos del equipo, evalúa a cada recurso e imprime
    el informe final consolidado en consola.

    Parámetros:
        matriz_equipo (list): Matriz bidimensional con el registro de todos los recursos.
    """
    print("=" * 65)
    print("INFORME DE CONTROL DE HORAS Y JORNADA LABORAL")
    print("=" * 65)
    print(f"{'RECURSO':<18} | {'HORAS SEMANALES':<16} | {'CLASIFICACIÓN':<18}")
    print("-" * 65)

    for registro in matriz_equipo:
        nombre, total_horas, clasificacion = calcular_y_clasificar_jornada(registro)
        print(f"{nombre:<18} | {total_horas:<16} | {clasificacion:<18}")

    print("=" * 65)


# Punto de entrada principal del programa
if __name__ == "__main__":
    generar_informe_jornadas(MATRIZ_HORAS_EQUIPO)