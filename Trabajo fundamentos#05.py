# Programa para calcular las horas trabajadas
# y clasificar la jornada laboral de cuatro recursos.

# Matriz con los nombres y las horas trabajadas
# durante los cinco días de la semana.

matriz = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 8, 8],
    ["Maria", 7, 8, 8, 7, 8],
    ["Juan", 8, 8, 8, 8, 7]
]


# Funcion para calcular y clasificar las horas
def calcular_jornada(recurso):

    nombre = recurso[0]

    # Sumar las horas de lunes a viernes
    total_horas = sum(recurso[1:])

    # Clasificar la jornada laboral
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total_horas, clasificacion


# Mostrar encabezado
print("========================================")
print("       REPORTE DE HORAS SEMANALES")
print("========================================")

# Recorrer la matriz y mostrar los resultados
for recurso in matriz:

    nombre, total, clasificacion = calcular_jornada(recurso)

    print("----------------------------------------")
    print("Nombre del recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)

print("----------------------------------------")
print("          FIN DEL REPORTE")
print("========================================")
