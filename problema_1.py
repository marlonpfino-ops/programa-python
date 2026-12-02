# Evaluación de compromiso en sesiones de plataforma digital
# Formato por fila: [ID del Cliente, Duración en segundos, Número de clics]

sesiones = [
    ["CLI-001", 240, 12],  # Alto: duracion > 180 y clics > 8
    ["CLI-002", 45, 5],    # Bajo: duracion < 60
    ["CLI-003", 120, 6],   # Medio: demás casos
    ["CLI-004", 190, 2],   # Bajo: clics < 3
    ["CLI-005", 180, 9],   # Medio: duracion no supera 180 estrictamente
]


def clasificar_compromiso(duracion, clics):
    """Calcula la clasificación de compromiso según duración y número de clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_reporte(matriz_sesiones):
    """Recorre la matriz y muestra el ID del cliente y su clasificación final."""
    print("ID Cliente | Nivel de compromiso")
    print("-" * 32)
    for fila in matriz_sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente} | {clasificacion}")


if __name__ == "__main__":
    generar_reporte(sesiones)