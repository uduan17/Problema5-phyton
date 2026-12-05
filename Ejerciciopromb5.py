# Problema 5: Cálculo de horas semanales y clasificación de jornada laboral

# 1. Matriz de 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_horas = [
    ["Ana Torres", 8, 8, 8, 8, 8],      # Total: 40 -> Horario estándar
    ["Carlos Ruiz", 9, 9, 8, 9, 8],     # Total: 43 -> Sobretiempo
    ["Luisa Gómez", 7, 8, 8, 7, 6],     # Total: 36 -> Horario estándar
    ["Mateo Díaz", 10, 8, 9, 8, 7]      # Total: 42 -> Sobretiempo
]

UMBRAL_HORAS = 40


def calcular_y_clasificar_jornada(recurso):
    """Calcula el total de horas semanales de un recurso y clasifica su jornada."""
    nombre = recurso[0]
    horas_dias = recurso[1:]
    total_horas = sum(horas_dias)

    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def mostrar_reporte(matriz):
    """Recorre la matriz e imprime el total de horas y la clasificación por recurso."""
    print("=== REPORTE SEMANAL DE JORNADA LABORAL ===")
    for recurso in matriz:
        nombre, total_horas, clasificacion = calcular_y_clasificar_jornada(recurso)
        print(f"Recurso: {nombre} | Total horas: {total_horas} | Clasificación: {clasificacion}")



if __name__ == "__main__":
    mostrar_reporte(matriz_horas)