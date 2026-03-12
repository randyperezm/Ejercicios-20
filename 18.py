suma_promedios = 0

bajo = 0
medio = 0
alto = 0

mejor_promedio = 0
mejor_estudiante = ""

for i in range(5):

    nombre = input("Nombre del estudiante: ")
    speaking = float(input("Nota speaking: "))
    listening = float(input("Nota listening: "))
    reading = float(input("Nota reading: "))

    promedio = (speaking + listening + reading) / 3

    suma_promedios += promedio

    if promedio < 60:
        bajo += 1

    elif promedio <= 79:
        medio += 1

    else:
        alto += 1

    if promedio > mejor_promedio:
        mejor_promedio = promedio
        mejor_estudiante = nombre

promedio_general = suma_promedios / 5

print("Promedio general del grupo:", promedio_general)
print("Mejor estudiante:", mejor_estudiante, "con promedio", mejor_promedio)
print("Nivel bajo:", bajo)
print("Nivel medio:", medio)
print("Nivel alto:", alto)