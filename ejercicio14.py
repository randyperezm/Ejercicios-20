capacidad = int(input("Ingrese la capacidad total de la sala: "))

ninos = 0
adultos = 0
adultos_mayores = 0

for i in range(capacidad):

    edad = int(input("Edad de la persona: "))

    if edad < 18:
        ninos += 1

    elif edad < 60:
        adultos += 1

    else:
        adultos_mayores += 1

total = ninos + adultos + adultos_mayores

print("Total de personas:", total)
print("Niños:", ninos)
print("Adultos:", adultos)
print("Adultos mayores:", adultos_mayores)

if total == capacidad:
    print("La sala se llenó")
else:
    print("La sala no se llenó")