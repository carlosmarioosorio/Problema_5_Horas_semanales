#Nombre del estudiante: Carlos Mario Osorio
#Grupo: 213022_837
#Programa: Ingeniería de Sistemas
# Problema 5: Registro de horas trabajadas durante la semana

# Matriz con 4 recursos y las horas trabajadas de lunes a viernes
# Formato: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]

matriz = [
    ["Carlos", 8, 8, 8, 8, 10],
    ["Ana", 8, 7, 8, 8, 8],
    ["Pedro", 9, 9, 9, 8, 9],
    ["Laura", 6, 8, 7, 8, 8]
]


# Funcion para calcular el total de horas semanales
def calcular_horas(recurso):
    total = 0

    for i in range(1, 6):
        total += recurso[i]

    return total


# Funcion para clasificar la jornada laboral
def clasificar_jornada(total):
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


# Mostrar resultados
print("==============================================")
print("       REPORTE DE HORAS SEMANALES")
print("==============================================")

for recurso in matriz:
    nombre = recurso[0]

    total = calcular_horas(recurso)

    clasificacion = clasificar_jornada(total)

    print("----------------------------------------------")
    print("Nombre del recurso:", nombre)
    print("Total de horas trabajadas:", total)
    print("Clasificacion de la jornada:", clasificacion)

print("----------------------------------------------")
print("Fin del reporte")
