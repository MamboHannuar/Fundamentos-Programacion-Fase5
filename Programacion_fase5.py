# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Estudiante: Hannuar David Suárez Cadena
# Ejercicio 5: Clasificación de la jornada laboral

# Constante de horas semanales
LIMITE_HORAS = 40

# Matriz de trabajadores y horas trabajadas
trabajadores = [
    ["Carlos", 8, 8, 8, 8, 8],
    ["María", 9, 8, 10, 8, 9],
    ["Andrés", 7, 8, 7, 8, 7],
    ["Laura", 10, 9, 8, 9, 10]
]

# Función para calcular y clasificar la jornada laboral
def calcular_jornada(horas):
    total_horas = sum(horas)

    if total_horas > LIMITE_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# Presentación del programa
print("=" * 60)
print("REPORTE DE HORAS SEMANALES TRABAJADAS")
print("=" * 60)

# Encabezado del reporte
print(f"{'Trabajador':<15}{'Total horas':<15}{'Clasificación'}")
print("-" * 60)

# Recorrido de la matriz de trabajadores
for trabajador in trabajadores:
    nombre = trabajador[0]
    horas = trabajador[1:]

    total, jornada = calcular_jornada(horas)

    print(f"{nombre:<15}{total:<15}{jornada}")

print("=" * 60)
print("Fin del reporte.")
