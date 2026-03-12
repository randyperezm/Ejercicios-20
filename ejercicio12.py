bajo = 0
medio = 0
alto = 0

for i in range(5):

    nombre = input("Nombre: ")
    dias = int(input("Dias asistidos en la semana: "))
    minutos = int(input("Minutos promedio entrenados por dia: "))

    if dias < 3:
        bajo += 1

    elif 3 <= dias <= 4:
        medio += 1

    else:
        alto += 1

print("Personas con bajo compromiso:", bajo)
print("Personas con compromiso medio:", medio)
print("Personas con compromiso alto:", alto)